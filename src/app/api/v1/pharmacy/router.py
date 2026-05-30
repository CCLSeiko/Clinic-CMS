"""藥局管理 API"""
from __future__ import annotations

import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.database import get_db
from src.app.models.models import Drug, DrugTypeEnum
from src.app.schemas.schemas import DrugCreate, DrugResponse, MessageResponse

router = APIRouter()


# ════════════════════════════════════════════
# 藥品資料庫
# ════════════════════════════════════════════

@router.post("/drugs", response_model=DrugResponse, status_code=201)
async def create_drug(
    data: DrugCreate,
    db: AsyncSession = Depends(get_db),
):
    """新增藥品至資料庫"""
    existing = await db.execute(select(Drug).where(Drug.code == data.code))
    if existing.scalar_one_or_none():
        raise HTTPException(400, detail="藥品代碼已存在")

    drug = Drug(**data.model_dump())
    db.add(drug)
    await db.flush()
    await db.refresh(drug)
    return drug


@router.get("/drugs", response_model=list[DrugResponse])
async def list_drugs(
    q: Optional[str] = Query(None, description="搜尋藥名/學名"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """藥品列表（支援搜尋）"""
    stmt = select(Drug).where(Drug.is_active.is_(True))
    if q:
        stmt = stmt.where(
            Drug.generic_name.ilike(f"%{q}%")
            | Drug.brand_name.ilike(f"%{q}%")
            | Drug.code.ilike(f"%{q}%")
        )
    stmt = stmt.offset(skip).limit(limit).order_by(Drug.generic_name)
    result = await db.execute(stmt)
    return result.scalars().all()


@router.get("/drugs/low-stock", response_model=list[DrugResponse])
async def get_low_stock_drugs(
    db: AsyncSession = Depends(get_db),
):
    """安全庫存警示：庫存低於安全量的藥品清單"""
    stmt = select(Drug).where(
        Drug.is_active.is_(True),
        Drug.current_stock <= Drug.min_stock,
    ).order_by(Drug.current_stock)
    result = await db.execute(stmt)
    return result.scalars().all()


@router.get("/drugs/expiring")
async def get_expiring_drugs(
    db: AsyncSession = Depends(get_db),
):
    """近效期藥品清單（需要批號管理擴充）"""
    # TODO: 批號管理功能擴充
    return {"message": "批號管理功能開發中", "items": []}


@router.patch("/drugs/{drug_id}/stock")
async def update_stock(
    drug_id: uuid.UUID,
    quantity: int = Query(..., description="增減數量（正數=入庫，負數=出庫）"),
    db: AsyncSession = Depends(get_db),
):
    """庫存異動（入庫/出庫）"""
    drug = await db.get(Drug, drug_id)
    if not drug:
        raise HTTPException(404, detail="藥品不存在")

    new_stock = drug.current_stock + quantity
    if new_stock < 0:
        raise HTTPException(400, detail="庫存不足")

    drug.current_stock = new_stock
    await db.flush()
    await db.refresh(drug)
    return {
        "id": str(drug.id),
        "name": drug.generic_name,
        "previous_stock": drug.current_stock - quantity,
        "current_stock": drug.current_stock,
        "change": quantity,
    }


# ════════════════════════════════════════════
# 調劑作業
# ════════════════════════════════════════════

@router.get("/dispense-queue")
async def get_dispense_queue(
    db: AsyncSession = Depends(get_db),
):
    """處方調劑佇列（待調劑的已完成看診）"""
    from src.app.models.models import Visit, Prescription, VisitStatusEnum

    stmt = (
        select(Visit)
        .where(Visit.status == VisitStatusEnum.COMPLETED)
        .order_by(Visit.created_at)
        .limit(30)
    )
    result = await db.execute(stmt)
    visits = result.scalars().all()

    queue = []
    for v in visits:
        rx_stmt = select(Prescription).where(Prescription.visit_id == v.id)
        rx_result = await db.execute(rx_stmt)
        rxs = rx_result.scalars().all()

        queue.append({
            "visit_id": str(v.id),
            "visit_no": v.visit_no,
            "patient_name": v.patient.name,
            "chart_no": v.patient.chart_no,
            "created_at": v.created_at.isoformat(),
            "prescriptions": [
                {
                    "drug": p.drug_name,
                    "dosage": p.dosage,
                    "quantity": float(p.quantity),
                }
                for p in rxs
            ],
        })

    return queue
