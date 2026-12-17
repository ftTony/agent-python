import jwt
from datetime import datetime, timedelta
from app.config import settings


def create_access_token(user_id: int) -> str:
    """
    创建JWT访问令牌
    """
    expire = datetime.now() + timedelta(hours=settings.JWT_EXPIRATION_HOURS)
    payload = {"user_id": user_id, "exp": expire}  # exp是固定key，不能写别的
    token = jwt.encode(
        payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )
    return token


def decode_access_token(token: str) -> dict:
    """
    解码JWT访问令牌
    """
    try:
        payload = jwt.decode(
            token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token has expired")
    except jwt.InvalidTokenError:
        raise Exception("Invalid token")
