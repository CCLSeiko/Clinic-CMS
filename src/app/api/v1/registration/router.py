"""掛號管理 API"""
from __future__ import annotations

import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func, or_
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.database import get_db
from src.app.models.models import (
    AppointmentTypeEnum,
    ClinicSession,
    Patient,
    PatientTypeEnum,
    Visit,
    VisitStatusEnum,
    User,
)
from src.app.schemas.schemas import (
    ClinicSessionCreate,
    ClinicSessionResponse,
    MessageResponse,
    PatientCreate,
    PatientResponse,
    PatientSearchResult,
    VisitCreate,
    VisitResponse,
)

router = APIRouter()


# ════════════════════════════════════════════
# 病患管理
# ════════════════════════════════════════════

@router.get("/patients/search", response_model=list[PatientSearchResult])
async def search_patients(
    q: str = Query(..., min_length=1, description="搜尋關鍵字 (病歷號/身分證/手機/姓名)"),
    db: AsyncSession = Depends(get_db),
):
    """快速搜尋病患（模糊搜尋）"""
    stmt = select(Patient).where(
        or_(
            Patient.chart_no.ilike(f"%{q}%"),
            Patient.id_card.ilike(f"%{q}%"),
            Patient.mobile.ilike(f"%{q}%"),
            Patient.name.ilike(f"%{q}%"),
        ),
        Patient.is_active.is_(True),
    ).limit(20)
    result = await db.execute(stmt)
    patients = result.scalars().all()
    return patients


@router.post("/patients", response_model=PatientResponse, status_code=201)
async def create_patient(
    data: PatientCreate,
    db: AsyncSession = Depends(get_db),
):
    """建立初診病患資料"""
    # 檢查身分證是否重複
    existing = await db.execute(
        select(Patient).where(Patient.id_card == data.id_card)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(400, detail="此身分證字號已存在")

    # 自動產生病歷號: C + YYYYMMDD + 3碼流水號
    from datetime import date
    today = date.today().isoformat().replace("-", "")
    today_count = await db.execute(
        select(func.count()).where(func.date(Patient.created_at) == func.current_date())
    )
    count = today_count.scalar() + 1
    chart_no = f"C{today}-{count:03d}"

    patient = Patient(
        chart_no=chart_no,
        **data.model_dump(),
    )
    db.add(patient)
    await db.flush()
    await db.refresh(patient)
    return patient


@router.get("/patients/{patient_id}", response_model=PatientResponse)
async def get_patient(
    patient_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """取得單一病患資料"""
    patient = await db.get(Patient, patient_id)
    if not patient:
        raise HTTPException(404, detail="病患不存在")
    return patient


@router.get("/patients", response_model=list[PatientSearchResult])
async def list_patients(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """病患列表"""
    stmt = select(Patient).where(Patient.is_active.is_(True)).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()


# ════════════════════════════════════════════
# 門診時段
# ════════════════════════════════════════════

@router.post("/sessions", response_model=ClinicSessionResponse, status_code=201)
async def create_session(
    data: ClinicSessionCreate,
    db: AsyncSession = Depends(get_db),
):
    """建立門診時段"""
    session = ClinicSession(**data.model_dump())
    db.add(session)
    await db.flush()
    await db.refresh(session)
    return session


@router.get("/sessions/today", response_model=list[ClinicSessionResponse])
async def get_today_sessions(db: AsyncSession = Depends(get_db)):
    """取得今日門診時段"""
    stmt = select(ClinicSession).where(
        ClinicSession.date == func.current_date(),
        ClinicSession.is_active.is_(True),
    )
    result = await db.execute(stmt)
    return result.scalars().all()


@router.get("/sessions/{session_id}/queue", response_model=list[VisitResponse])
async def get_session_queue(
    session_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """取得某診間看診佇列（依號碼排序）"""
    stmt = (
        select(Visit)
        .where(Visit.session_id == session_id)
        .order_by(Visit.visit_no)
    )
    result = await db.execute(stmt)
    return result.scalars().all()


# ════════════════════════════════════════════
# 掛號作業
# ════════════════════════════════════════════

@router.post("/visits", response_model=VisitResponse, status_code=201)
async def create_visit(
    data: VisitCreate,
    user_id: uuid.UUID = Query(...),  # TODO: 改為 JWT 認證
    db: AsyncSession = Depends(get_db),
):
    """現場/預約掛號"""
    # 確認病患存在
    patient = await db.get(Patient, data.patient_id)
    if not patient:
        raise HTTPException(404, detail="病患不存在")

    # 確認門診時段有效
    session = await db.get(ClinicSession, data.session_id)
    if not session or not session.is_active:
        raise HTTPException(400, detail="該門診時段已關閉")

    # 取得該診次目前最大號碼
    max_no = await db.execute(
        select(func.coalesce(func.max(Visit.visit_no), 0)).where(
            Visit.session_id == data.session_id
        )
    )
    next_no = max_no.scalar() + 1

    visit = Visit(
        visit_no=next_no,
        created_by=user_id,
        **data.model_dump(exclude={"patient_id"}),
        patient_id=data.patient_id,
    )
    db.add(visit)
    await db.flush()
    await db.refresh(visit)
    return visit


@router.patch("/visits/{visit_id}/status", response_model=VisitResponse)
async def update_visit_status(
    visit_id: uuid.UUID,
    status: VisitStatusEnum,
    db: AsyncSession = Depends(get_db),
):
    """更新就診狀態 (等候中→呼叫中→看診中→已完成)"""
    visit = await db.get(Visit, visit_id)
    if not visit:
        raise HTTPException(404, detail="就診紀錄不存在")
    visit.status = status
    await db.flush()
    await db.refresh(visit)
    return visit


@router.post("/visits/{visit_id}/reset-no-show", response_model=VisitResponse)
async def reset_no_show(
    visit_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """過號報到：插入 2~3 位後"""
    visit = await db.get(Visit, visit_id)
    if not visit:
        raise HTTPException(404, detail="就診紀錄不存在")
    if visit.status != VisitStatusEnum.NO_SHOW:
        raise HTTPException(400, detail="僅過號狀態可報到")

    visit.status = VisitStatusEnum.WAITING
    await db.flush()
    await db.refresh(visit)
    return visit
