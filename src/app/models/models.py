"""Clinic-CMS 核心資料表模型"""
from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.app.core.database import Base

# ──────────────────────────────────────────────
# 列舉 (Enums)
# ──────────────────────────────────────────────

from enum import Enum as PyEnum


class GenderEnum(str, PyEnum):
    MALE = "M"
    FEMALE = "F"


class PatientTypeEnum(str, PyEnum):
    NEW = "new"          # 初診
    RETURN = "return"    # 複診


class AppointmentTypeEnum(str, PyEnum):
    WALK_IN = "walk_in"           # 現場
    BOOKED = "booked"             # 預約
    ONLINE = "online"             # 網路
    APP = "app"                   # App
    PHONE = "phone"               # 電話


class VisitStatusEnum(str, PyEnum):
    WAITING = "waiting"           # 等候中
    CALLING = "calling"           # 呼叫中
    IN_PROGRESS = "in_progress"   # 看診中
    COMPLETED = "completed"       # 已看診
    NO_SHOW = "no_show"           # 未到
    CANCELLED = "cancelled"       # 已取消


class DrugTypeEnum(str, PyEnum):
    GENERAL = "general"           # 一般藥品
    CONTROLLED = "controlled"     # 管制藥品
    ANTIBIOTIC = "antibiotic"     # 抗生素


# ──────────────────────────────────────────────
# 使用者 / 帳號
# ──────────────────────────────────────────────

class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    display_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[Optional[str]] = mapped_column(String(255), unique=True)
    role: Mapped[str] = mapped_column(String(20), default="staff")  # admin | doctor | pharmacist | staff
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


# ──────────────────────────────────────────────
# 病患
# ──────────────────────────────────────────────

class Patient(Base):
    __tablename__ = "patients"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    chart_no: Mapped[str] = mapped_column(String(20), unique=True, index=True, comment="病歷號")
    id_card: Mapped[str] = mapped_column(String(20), unique=True, index=True, comment="身分證字號")
    nhk_card_no: Mapped[Optional[str]] = mapped_column(String(20), comment="健保卡號")
    name: Mapped[str] = mapped_column(String(100), index=True)
    gender: Mapped[GenderEnum] = mapped_column(Enum(GenderEnum))
    birth_date: Mapped[date] = mapped_column(Date)
    phone: Mapped[Optional[str]] = mapped_column(String(20))
    mobile: Mapped[Optional[str]] = mapped_column(String(20))
    email: Mapped[Optional[str]] = mapped_column(String(255))
    address: Mapped[Optional[str]] = mapped_column(String(500))
    emergency_contact: Mapped[Optional[str]] = mapped_column(String(100))
    emergency_phone: Mapped[Optional[str]] = mapped_column(String(20))
    allergy_info: Mapped[Optional[str]] = mapped_column(Text, comment="過敏史")
    past_history: Mapped[Optional[str]] = mapped_column(Text, comment="既往病史")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    # relationships
    visits: Mapped[list["Visit"]] = relationship(back_populates="patient", lazy="selectin")


# ──────────────────────────────────────────────
# 醫師
# ──────────────────────────────────────────────

class Doctor(Base):
    __tablename__ = "doctors"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    code: Mapped[str] = mapped_column(String(20), unique=True, index=True, comment="醫師代碼")
    name: Mapped[str] = mapped_column(String(100))
    license_no: Mapped[Optional[str]] = mapped_column(String(50), comment="醫師證書字號")
    specialty: Mapped[Optional[str]] = mapped_column(String(200), comment="專科")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    user_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=True
    )


# ──────────────────────────────────────────────
# 門診時段 / 班表
# ──────────────────────────────────────────────

class ClinicSession(Base):
    __tablename__ = "clinic_sessions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    doctor_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("doctors.id"), index=True
    )
    date: Mapped[date] = mapped_column(Date, index=True)
    period: Mapped[str] = mapped_column(String(10), comment="早診/午診/晚診")
    room: Mapped[Optional[str]] = mapped_column(String(20), comment="診間")
    max_patients: Mapped[int] = mapped_column(Integer, default=50)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # relationships
    visits: Mapped[list["Visit"]] = relationship(back_populates="session", lazy="selectin")
    doctor: Mapped[Doctor] = relationship(lazy="joined")


# ──────────────────────────────────────────────
# 掛號 / 就診紀錄
# ──────────────────────────────────────────────

class Visit(Base):
    __tablename__ = "visits"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    visit_no: Mapped[int] = mapped_column(Integer, comment="當診號碼牌")
    patient_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("patients.id"), index=True
    )
    session_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("clinic_sessions.id"), index=True
    )
    patient_type: Mapped[PatientTypeEnum] = mapped_column(Enum(PatientTypeEnum))
    appointment_type: Mapped[AppointmentTypeEnum] = mapped_column(Enum(AppointmentTypeEnum))
    status: Mapped[VisitStatusEnum] = mapped_column(
        Enum(VisitStatusEnum), default=VisitStatusEnum.WAITING
    )
    chief_complaint: Mapped[Optional[str]] = mapped_column(Text, comment="主訴")
    created_by: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id")
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # relationships
    patient: Mapped[Patient] = relationship(back_populates="visits", lazy="joined")
    session: Mapped[ClinicSession] = relationship(back_populates="visits")
    medical_records: Mapped[list["MedicalRecord"]] = relationship(
        back_populates="visit", lazy="selectin"
    )


# ──────────────────────────────────────────────
# 電子病歷 (EMR) — SOAP 結構
# ──────────────────────────────────────────────

class MedicalRecord(Base):
    __tablename__ = "medical_records"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    visit_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("visits.id"), unique=True, index=True
    )
    subjective: Mapped[Optional[str]] = mapped_column(Text, comment="S — 主訴/現病史")
    objective: Mapped[Optional[str]] = mapped_column(Text, comment="O — 身體檢查/生命徵象")
    assessment: Mapped[Optional[str]] = mapped_column(Text, comment="A — 診斷")
    plan: Mapped[Optional[str]] = mapped_column(Text, comment="P — 治療計畫")
    diagnosis_code: Mapped[Optional[str]] = mapped_column(String(50), comment="ICD-10")
    signed_by: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("doctors.id"), nullable=True
    )
    signed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    visit: Mapped[Visit] = relationship(back_populates="medical_records")


# ──────────────────────────────────────────────
# 處方明細
# ──────────────────────────────────────────────

class Prescription(Base):
    __tablename__ = "prescriptions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    visit_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("visits.id"), index=True
    )
    drug_name: Mapped[str] = mapped_column(String(200), comment="藥品名稱")
    dosage: Mapped[str] = mapped_column(String(50), comment="劑量")
    frequency: Mapped[str] = mapped_column(String(50), comment="頻率")
    route: Mapped[str] = mapped_column(String(20), default="PO", comment="給藥途徑")
    duration_days: Mapped[int] = mapped_column(Integer, comment="天數")
    quantity: Mapped[Decimal] = mapped_column(Numeric(10, 2), comment="總量")
    note: Mapped[Optional[str]] = mapped_column(Text)
    is_chronic: Mapped[bool] = mapped_column(Boolean, default=False, comment="慢性病連續處方")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


# ──────────────────────────────────────────────
# 藥品庫存
# ──────────────────────────────────────────────

class Drug(Base):
    __tablename__ = "drugs"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    code: Mapped[str] = mapped_column(String(50), unique=True, index=True, comment="藥品代碼")
    generic_name: Mapped[str] = mapped_column(String(200), comment="學名")
    brand_name: Mapped[Optional[str]] = mapped_column(String(200), comment="商品名")
    category: Mapped[Optional[str]] = mapped_column(String(100), comment="ATC分類")
    dosage_form: Mapped[Optional[str]] = mapped_column(String(50), comment="劑型")
    strength: Mapped[Optional[str]] = mapped_column(String(50), comment="規格")
    unit: Mapped[str] = mapped_column(String(20), default="粒")
    drug_type: Mapped[DrugTypeEnum] = mapped_column(
        Enum(DrugTypeEnum), default=DrugTypeEnum.GENERAL
    )
    nhip_code: Mapped[Optional[str]] = mapped_column(String(50), comment="健保給付代碼")
    nhip_price: Mapped[Optional[Decimal]] = mapped_column(Numeric(12, 2), comment="健保給付價")
    min_stock: Mapped[int] = mapped_column(Integer, default=100, comment="安全庫存量")
    current_stock: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


# ──────────────────────────────────────────────
# 批價單
# ──────────────────────────────────────────────

class BillingItem(Base):
    __tablename__ = "billing_items"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    visit_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("visits.id"), index=True
    )
    item_type: Mapped[str] = mapped_column(
        String(20), comment="registration_fee | consultation | drug | procedure"
    )
    item_name: Mapped[str] = mapped_column(String(200))
    quantity: Mapped[int] = mapped_column(Integer, default=1)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    total_price: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    is_nhi: Mapped[bool] = mapped_column(Boolean, default=True, comment="是否健保給付")
    is_paid: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
