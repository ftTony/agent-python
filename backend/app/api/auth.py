from fastapi import APIRouter, Depends
from app.schemas.auth import LoginRequest, LoginResponse
from app.database import get_db
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserResponse
from app.utils.password import verify_password
from app.utils.jwt import create_access_token
from app.common.response import Response
from app.common.exceptions import BusinessException

router = APIRouter(prefix="/auth", tags=["权限验证"])


@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    """
    用户登录
    """
    user = db.query(User).filter(User.username == data.username).first()
    if not user:
        raise BusinessException(message="用户名或密码错误", code=401)
    token = create_access_token(user.id)  # 创建JWT访问令牌
    if not verify_password(data.password, user.password):
        raise BusinessException(message="用户名或密码错误", code=401)
    # 验证帐号的状态
    if not user.status == 1:
        raise BusinessException(message="账号已被禁用", code=403)
    return Response.success(
        data=LoginResponse(
            token=token,
            user=UserResponse.model_validate(user),
        ).model_dump(),
        message="登录成功",
    )
