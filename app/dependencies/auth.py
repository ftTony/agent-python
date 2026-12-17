from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.database import get_db
from app.utils.jwt import decode_access_token
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    """
    获取当前登录的用户
    """
    try:
        print("token:", token)
        decoded_token = decode_access_token(token)
    except Exception:
        raise HTTPException(status_code=401, detail="登录已过期，请重新登录")
    user_id = decoded_token.get("user_id")
    if user_id is None:
        raise HTTPException(status_code=401, detail="无效的登录凭证")
    user = db.query(User).filter(User.id == user_id).first()
    if user.status != 1:
        raise HTTPException(status_code=403, detail="账号已被禁用")
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
