from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
import jwt
from src.config import Config
import uuid
import logging

logger = logging.getLogger(__name__)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

ACCESS_TOKEN_EXPIRE = timedelta(minutes=15)


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(
    user_data: dict,
    expires_delta: timedelta = ACCESS_TOKEN_EXPIRE,
    refresh: bool = False
) -> str:
    payload = {
        "user": user_data,
        "exp": datetime.now(timezone.utc) + expires_delta,
        "jti": str(uuid.uuid4()),
        "refresh": refresh,  
    }
    return jwt.encode(payload, Config.JWT_SECRET_KEY, algorithm=Config.JWT_ALGORITHM)

def decode_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(
            token,
            Config.JWT_SECRET_KEY,
            algorithms=[Config.JWT_ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        logger.exception("Token has expired")
        return None
    except jwt.InvalidTokenError:
        logger.exception("Invalid token")
        return None