"""Clinic-CMS 應用入口 — 開發用"""
from src.app.main import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.app.main:app", host="0.0.0.0", port=8000, reload=True)
