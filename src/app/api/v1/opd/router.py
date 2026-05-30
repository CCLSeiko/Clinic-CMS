"""醫生看診系統 (OPD) API"""
from __future__ import annotations

import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.database import get_db
from src.app.models.models import (
    MedicalRecord,
    Prescription,
    Visit,
    VisitStatusEnum,
)
from src.app.schemas.schemas import (
    MedicalRecordCreate,
    MedicalRecordResponse,
    PrescriptionCreate,
    PrescriptionResponse,
    MessageResponse,
)

router = APIRouter()


# ════════════════════════════════════════════
# 看診佇列
# ════════════════════════════════════════════

@router.get("/queue")
async def get_opd_queue(
    session_id: Optional[uuid.UUID] = Query(None),
    db: AsyncSession = Depends(get_db),
):
    """取得醫生待看診佇列"""
    stmt = select(Visit).where(
        Visit.status.in_([VisitStatusEnum.WAITING, VisitStatusEnum.CALLING])
    )
    if session_id:
        stmt = stmt.where(Visit.session_id == session_id)
    stmt = stmt.order_by(Visit.visit_no)
    result = await db.execute(stmt)
    visits = result.scalars().all()

    return [
        {
            "id": v.id,
            "visit_no": v.visit_no,
            "status": v.status.value,
            "patient_name": v.patient.name,
            "patient_id": str(v.patient.id),
            "chart_no": v.patient.chart_no,
            "chief_complaint": v.chief_complaint,
            "patient_type": v.patient_type.value,
        }
        for v in visits
    ]


# ════════════════════════════════════════════
# 電子病歷 (EMR) — SOAP
# ════════════════════════════════════════════

@router.post("/visits/{visit_id}/emr", response_model=MedicalRecordResponse, status_code=201)
async def create_emr(
    visit_id: uuid.UUID,
    data: MedicalRecordCreate,
    db: AsyncSession = Depends(get_db),
):
    """建立/更新 SOAP 電子病歷"""
    visit = await db.get(Visit, visit_id)
    if not visit:
        raise HTTPException(404, detail="就診紀錄不存在")

    # 檢查是否已有病歷 (一筆就診一筆病歷)
    existing = await db.execute(
        select(MedicalRecord).where(MedicalRecord.visit_id == visit_id)
    )
    record = existing.scalar_one_or_none()
    if record:
        # 更新
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(record, field, value)
    else:
        record = MedicalRecord(visit_id=visit_id, **data.model_dump())
        db.add(record)

    await db.flush()
    await db.refresh(record)
    return record


@router.get("/visits/{visit_id}/emr", response_model=MedicalRecordResponse)
async def get_emr(
    visit_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """取得 SOAP 電子病歷"""
    stmt = select(MedicalRecord).where(MedicalRecord.visit_id == visit_id)
    result = await db.execute(stmt)
    record = result.scalar_one_or_none()
    if not record:
        raise HTTPException(404, detail="尚無病歷資料")
    return record


@router.post("/visits/{visit_id}/sign")
async def sign_emr(
    visit_id: uuid.UUID,
    doctor_id: uuid.UUID = Query(...),
    db: AsyncSession = Depends(get_db),
):
    """電子簽章完成病歷"""
    stmt = select(MedicalRecord).where(MedicalRecord.visit_id == visit_id)
    result = await db.execute(stmt)
    record = result.scalar_one_or_none()
    if not record:
        raise HTTPException(404, detail="尚無病歷資料")

    from datetime import datetime, timezone
    record.signed_by = doctor_id
    record.signed_at = datetime.now(timezone.utc)

    # 自動將就診狀態設為已完成
    visit = await db.get(Visit, visit_id)
    if visit:
        visit.status = VisitStatusEnum.COMPLETED

    await db.flush()
    return {"message": "病歷已完成簽章", "signed_at": record.signed_at.isoformat()}


# ════════════════════════════════════════════
# 處方
# ════════════════════════════════════════════

@router.post("/visits/{visit_id}/prescriptions", response_model=PrescriptionResponse, status_code=201)
async def add_prescription(
    visit_id: uuid.UUID,
    data: PrescriptionCreate,
    db: AsyncSession = Depends(get_db),
):
    """新增處方明細"""
    visit = await db.get(Visit, visit_id)
    if not visit:
        raise HTTPException(404, detail="就診紀錄不存在")

    prescription = Prescription(visit_id=visit_id, **data.model_dump())
    db.add(prescription)
    await db.flush()
    await db.refresh(prescription)
    return prescription


@router.get("/visits/{visit_id}/prescriptions", response_model=list[PrescriptionResponse])
async def get_prescriptions(
    visit_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """取得就診處方列表"""
    stmt = select(Prescription).where(Prescription.visit_id == visit_id)
    result = await db.execute(stmt)
    return result.scalars().all()


# ════════════════════════════════════════════
# 病患病史查詢
# ════════════════════════════════════════════

@router.get("/patients/{patient_id}/history")
async def get_patient_history(
    patient_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """取得病患歷史就診紀錄"""
    stmt = (
        select(Visit)
        .where(Visit.patient_id == patient_id)
        .order_by(Visit.created_at.desc())
        .limit(50)
    )
    result = await db.execute(stmt)
    visits = result.scalars().all()

    history = []
    for v in visits:
        # 取得病歷摘要
        emr_stmt = select(MedicalRecord).where(MedicalRecord.visit_id == v.id)
        emr_result = await db.execute(emr_stmt)
        record = emr_result.scalar_one_or_none()

        # 取得處方
        rx_stmt = select(Prescription).where(Prescription.visit_id == v.id)
        rx_result = await db.execute(rx_stmt)
        prescriptions = rx_result.scalars().all()

        history.append({
            "visit_id": str(v.id),
            "date": v.created_at.isoformat(),
            "status": v.status.value,
            "diagnosis": record.assessment if record else None,
            "diagnosis_code": record.diagnosis_code if record else None,
            "medications": [
                {"drug": p.drug_name, "dosage": p.dosage, "days": p.duration_days}
                for p in prescriptions
            ],
        })

    return history
