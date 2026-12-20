from sqlalchemy.orm import Session
from app.database import get_db
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserResponse
from app.schemas.auth import LoginResponse, RegistRequest
from app.utils.password import verify_password, hash_password
from app.utils.jwt import create_access_token
from app.schemas.auth import LoginRequest
from app.common.exceptions import BusinessException


def login(db: Session, data: LoginRequest):
    """用户登录"""
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not verify_password(data.password, user.password):
        raise BusinessException(message="用户名或密码错误", code=401)
    # 验证帐号的状态
    if not user.status == 1:
        raise BusinessException(message="账号已被禁用", code=403)

    token = create_access_token(user.id)  # 创建JWT访问令牌

    return LoginResponse(
        token=token,
        user=UserResponse.model_validate(user),
    ).model_dump()


def register(db: Session, data: RegistRequest):
    user = db.query(User).filter(User.username == data.username).first()

    if user:
        raise BusinessException(message="帐号已存在")
    User(
        username=data.username,
        password=hash_password(data.password),
        name=data.name or data.username,
        role="student",
        status=1,
    )
    db.add(user_model)
    db.commit()
    db.flush()
