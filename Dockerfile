# syntax = docker/dockerfile:1
FROM python:3.11-slim

WORKDIR /app

# 系統依賴
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

# Python 依賴
COPY pyproject.toml .
RUN pip install --no-cache-dir .

# 程式碼
COPY src/ src/
COPY run.py .

EXPOSE 8000

CMD ["uvicorn", "src.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
