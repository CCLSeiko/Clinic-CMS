"""FastAPI 主應用程式"""
from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.app.core.config import settings
from src.app.api.v1.registration import router as registration_router
from src.app.api.v1.opd import router as opd_router
from src.app.api.v1.pharmacy import router as pharmacy_router
from src.app.api.v1.billing import router as billing_router

app = FastAPI(
    title=settings.APP_NAME,
    description="診所管理系統 API (掛號 / OPD / 藥局 / 批價)",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── 根路徑 ──

@app.get("/")
async def root():
    return {
        "app": settings.APP_NAME,
        "version": "0.1.0",
        "status": "running",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


# ── 註冊路由 ──

app.include_router(
    registration_router.router,
    prefix=f"{settings.API_V1_PREFIX}/registration",
    tags=["掛號管理"],
)

app.include_router(
    opd_router.router,
    prefix=f"{settings.API_V1_PREFIX}/opd",
    tags=["醫生看診 (OPD)"],
)

app.include_router(
    pharmacy_router.router,
    prefix=f"{settings.API_V1_PREFIX}/pharmacy",
    tags=["藥局管理"],
)

app.include_router(
    billing_router.router,
    prefix=f"{settings.API_V1_PREFIX}/billing",
    tags=["批價財務"],
)
