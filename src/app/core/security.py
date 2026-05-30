"""認證與安全工具（JWT + 密碼雜湊）"""
from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from passlib.context import CryptContext

from src.app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain: str, hashed: str) -> bool:
    """驗證明文密碼 vs 雜湊值"""
    return pwd_context.verify(plain, hashed)


def hash_password(password: str) -> str:
    """回傳 bcrypt 雜湊"""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: int | None = None) -> str:
    """建立 JWT access token"""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=expires_delta or settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> dict | None:
    """解碼並驗證 JWT token，失敗回傳 None"""
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        return None
