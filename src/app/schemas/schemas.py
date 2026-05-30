"""Pydantic schemas — 請求/回應資料驗證"""
from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

from src.app.models.models import (
    AppointmentTypeEnum,
    GenderEnum,
    PatientTypeEnum,
    VisitStatusEnum,
)


# ── 病患 ──

class PatientCreate(BaseModel):
    id_card: str = Field(..., max_length=20, description="身分證字號")
    nhk_card_no: Optional[str] = Field(None, max_length=20)
    name: str = Field(..., max_length=100)
    gender: GenderEnum
    birth_date: date
    phone: Optional[str] = None
    mobile: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None
    emergency_phone: Optional[str] = None
    allergy_info: Optional[str] = None
    past_history: Optional[str] = None


class PatientResponse(BaseModel):
    id: uuid.UUID
    chart_no: str
    id_card: str
    name: str
    gender: GenderEnum
    birth_date: date
    phone: Optional[str] = None
    mobile: Optional[str] = None
    email: Optional[str] = None
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class PatientSearchResult(BaseModel):
    id: uuid.UUID
    chart_no: str
    name: str
    id_card: str
    gender: GenderEnum
    birth_date: date
    phone: Optional[str] = None
    allergy_info: Optional[str] = None


# ── 掛號 ──

class VisitCreate(BaseModel):
    patient_id: uuid.UUID
    session_id: uuid.UUID
    patient_type: PatientTypeEnum
    appointment_type: AppointmentTypeEnum = AppointmentTypeEnum.WALK_IN
    chief_complaint: Optional[str] = None


class VisitResponse(BaseModel):
    id: uuid.UUID
    visit_no: int
    patient_id: uuid.UUID
    session_id: uuid.UUID
    patient_type: PatientTypeEnum
    appointment_type: AppointmentTypeEnum
    status: VisitStatusEnum
    chief_complaint: Optional[str] = None
    created_at: datetime
    patient: Optional[PatientSearchResult] = None

    model_config = {"from_attributes": True}


# ── 門診時段 ──

class ClinicSessionCreate(BaseModel):
    doctor_id: uuid.UUID
    date: date
    period: str = Field(..., pattern=r"^(早診|午診|晚診)$")
    room: Optional[str] = None
    max_patients: int = 50


class ClinicSessionResponse(BaseModel):
    id: uuid.UUID
    doctor_id: uuid.UUID
    date: date
    period: str
    room: Optional[str] = None
    max_patients: int
    is_active: bool

    model_config = {"from_attributes": True}


# ── 看診 / EMR ──

class MedicalRecordCreate(BaseModel):
    subjective: Optional[str] = None
    objective: Optional[str] = None
    assessment: Optional[str] = None
    plan: Optional[str] = None
    diagnosis_code: Optional[str] = None


class MedicalRecordResponse(BaseModel):
    id: uuid.UUID
    visit_id: uuid.UUID
    subjective: Optional[str] = None
    objective: Optional[str] = None
    assessment: Optional[str] = None
    plan: Optional[str] = None
    diagnosis_code: Optional[str] = None
    signed_by: Optional[uuid.UUID] = None
    signed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ── 處方 ──

class PrescriptionCreate(BaseModel):
    drug_name: str
    dosage: str
    frequency: str
    route: str = "PO"
    duration_days: int
    quantity: Decimal
    note: Optional[str] = None
    is_chronic: bool = False


class PrescriptionResponse(BaseModel):
    id: uuid.UUID
    drug_name: str
    dosage: str
    frequency: str
    route: str
    duration_days: int
    quantity: Decimal
    note: Optional[str] = None
    is_chronic: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# ── 藥品 ──

class DrugCreate(BaseModel):
    code: str
    generic_name: str
    brand_name: Optional[str] = None
    category: Optional[str] = None
    dosage_form: Optional[str] = None
    strength: Optional[str] = None
    unit: str = "粒"
    drug_type: str = "general"
    nhip_code: Optional[str] = None
    nhip_price: Optional[Decimal] = None
    min_stock: int = 100
    current_stock: int = 0


class DrugResponse(BaseModel):
    id: uuid.UUID
    code: str
    generic_name: str
    brand_name: Optional[str] = None
    category: Optional[str] = None
    drug_type: str
    current_stock: int
    min_stock: int
    is_active: bool

    model_config = {"from_attributes": True}


# ── 批價 ──

class BillingItemResponse(BaseModel):
    id: uuid.UUID
    item_type: str
    item_name: str
    quantity: int
    unit_price: Decimal
    total_price: Decimal
    is_nhi: bool
    is_paid: bool

    model_config = {"from_attributes": True}


# ── 通用 ──

class PaginatedResponse(BaseModel):
    items: list
    total: int
    page: int
    page_size: int


class MessageResponse(BaseModel):
    message: str
