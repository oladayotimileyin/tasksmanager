import logging
from datetime import datetime, timedelta
from typing import Optional

from fastapi import Depends, HTTPException, Query, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

logger = logging.getLogger(__name__)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security_scheme = HTTPBearer(auto_error=False)

# Log startup warning when debug mode auth bypass is active
if settings.DEBUG:
    logger.warning(
        "DEBUG mode is enabled: authentication bypass is active. "
        "Do NOT use DEBUG=True in production."
    )


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except JWTError:
        return None


async def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security_scheme),
    user_id: Optional[str] = Query(None, description="Dev mode: pass user_id directly"),
) -> str:
    """Get current user ID from JWT token or dev mode query param.

    In development mode (DEBUG=True), accepts user_id as a query parameter
    only when ALLOW_USER_IMPERSONATION=true is also set.
    In production, requires a valid JWT Bearer token.
    """
    # Dev mode: accept user_id query param only with explicit opt-in
    if settings.DEBUG and user_id and settings.ALLOW_USER_IMPERSONATION:
        logger.warning("User impersonation active: request using user_id=%s", user_id)
        return user_id

    if credentials:
        payload = decode_access_token(credentials.credentials)
        if payload and "sub" in payload:
            return payload["sub"]

    # Default dev user if no auth provided and debug mode
    if settings.DEBUG:
        logger.warning("No credentials provided, falling back to dev-user-001")
        return "dev-user-001"

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Not authenticated",
        headers={"WWW-Authenticate": "Bearer"},
    )
