"""批價財務 API"""
from __future__ import annotations

import uuid
from datetime import date
from decimal import Decimal
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func, extract
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.database import get_db
from src.app.models.models import BillingItem, Visit, VisitStatusEnum

router = APIRouter()


# ════════════════════════════════════════════
# 批價計算
# ════════════════════════════════════════════

@router.post("/visits/{visit_id}/calculate")
async def calculate_billing(
    visit_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """自動產生就診費用項目"""
    visit = await db.get(Visit, visit_id)
    if not visit:
        raise HTTPException(404, detail="就診紀錄不存在")

    # 檢查是否已批價
    existing = await db.execute(
        select(BillingItem).where(BillingItem.visit_id == visit_id)
    )
    if existing.first():
        raise HTTPException(400, detail="該就診已批價完成")

    items = []

    # 1. 掛號費
    registration_fee = Decimal("150.00")
    items.append(BillingItem(
        visit_id=visit_id,
        item_type="registration_fee",
        item_name="掛號費",
        quantity=1,
        unit_price=registration_fee,
        total_price=registration_fee,
        is_nhi=False,
    ))

    # 2. 部分負擔 (健保)
    copayment = Decimal("100.00")
    items.append(BillingItem(
        visit_id=visit_id,
        item_type="consultation",
        item_name="健保部分負擔",
        quantity=1,
        unit_price=copayment,
        total_price=copayment,
        is_nhi=True,
    ))

    # 3. 診察費 (健保給付)
    exam_fee = Decimal("350.00")
    items.append(BillingItem(
        visit_id=visit_id,
        item_type="consultation",
        item_name="診察費",
        quantity=1,
        unit_price=exam_fee,
        total_price=exam_fee,
        is_nhi=True,
    ))

    # 寫入資料庫
    for item in items:
        db.add(item)

    await db.flush()

    total = sum(item.total_price for item in items)
    return {
        "visit_id": str(visit_id),
        "items": [
            {
                "item_type": i.item_type,
                "item_name": i.item_name,
                "quantity": i.quantity,
                "unit_price": float(i.unit_price),
                "total_price": float(i.total_price),
                "is_nhi": i.is_nhi,
            }
            for i in items
        ],
        "total": float(total),
        "nhi_total": float(sum(i.total_price for i in items if i.is_nhi)),
        "out_of_pocket": float(sum(i.total_price for i in items if not i.is_nhi)),
    }


@router.get("/visits/{visit_id}/billing")
async def get_billing(
    visit_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """查詢批價明細"""
    stmt = select(BillingItem).where(BillingItem.visit_id == visit_id)
    result = await db.execute(stmt)
    items = result.scalars().all()

    if not items:
        raise HTTPException(404, detail="尚無批價資料")

    return {
        "visit_id": str(visit_id),
        "items": [
            {
                "id": str(i.id),
                "item_type": i.item_type,
                "item_name": i.item_name,
                "quantity": i.quantity,
                "unit_price": float(i.unit_price),
                "total_price": float(i.total_price),
                "is_nhi": i.is_nhi,
                "is_paid": i.is_paid,
            }
            for i in items
        ],
        "total": float(sum(i.total_price for i in items)),
        "paid": all(i.is_paid for i in items),
    }


@router.post("/visits/{visit_id}/pay")
async def pay_billing(
    visit_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """結帳繳費"""
    stmt = select(BillingItem).where(BillingItem.visit_id == visit_id)
    result = await db.execute(stmt)
    items = result.scalars().all()

    if not items:
        raise HTTPException(404, detail="尚無批價資料")

    for item in items:
        item.is_paid = True

    await db.flush()
    return {
        "message": "繳費完成",
        "visit_id": str(visit_id),
        "total_paid": float(sum(i.total_price for i in items)),
    }


# ════════════════════════════════════════════
# 營運報表
# ════════════════════════════════════════════

@router.get("/reports/daily")
async def daily_report(
    report_date: date = Query(default_factory=date.today),
    db: AsyncSession = Depends(get_db),
):
    """每日營收報表"""
    stmt = (
        select(BillingItem)
        .where(func.date(BillingItem.created_at) == report_date)
    )
    result = await db.execute(stmt)
    items = result.scalars().all()

    nhi_total = sum(i.total_price for i in items if i.is_nhi)
    self_pay_total = sum(i.total_price for i in items if not i.is_nhi)

    return {
        "date": report_date.isoformat(),
        "total_revenue": float(nhi_total + self_pay_total),
        "nhi_total": float(nhi_total),
        "self_pay_total": float(self_pay_total),
        "visit_count": len(set(i.visit_id for i in items)),
        "details": {
            "registration_fees": float(
                sum(i.total_price for i in items if i.item_type == "registration_fee")
            ),
            "consultation_fees": float(
                sum(i.total_price for i in items if i.item_type == "consultation")
            ),
            "drug_fees": float(
                sum(i.total_price for i in items if i.item_type == "drug")
            ),
            "procedure_fees": float(
                sum(i.total_price for i in items if i.item_type == "procedure")
            ),
        },
    }


@router.get("/reports/monthly")
async def monthly_report(
    year: int = Query(default_factory=lambda: date.today().year),
    month: int = Query(default_factory=lambda: date.today().month, ge=1, le=12),
    db: AsyncSession = Depends(get_db),
):
    """每月營運報表"""
    stmt = (
        select(BillingItem)
        .where(
            extract("year", BillingItem.created_at) == year,
            extract("month", BillingItem.created_at) == month,
        )
    )
    result = await db.execute(stmt)
    items = result.scalars().all()

    return {
        "year": year,
        "month": month,
        "total_revenue": float(sum(i.total_price for i in items)),
        "nhi_total": float(sum(i.total_price for i in items if i.is_nhi)),
        "self_pay_total": float(sum(i.total_price for i in items if not i.is_nhi)),
        "visit_count": len(set(i.visit_id for i in items)),
        "paid_count": len([i for i in items if i.is_paid]),
    }
