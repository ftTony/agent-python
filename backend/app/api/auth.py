from fastapi import APIRouter, Depends
from app.schemas.auth import LoginRequest, RegistRequest
from app.database import get_db
from sqlalchemy.orm import Session
from app.common.response import Response
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["权限验证"])


@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    """
    登录api
    """
    result = auth_service.login(db, data)
    return Response.success(
        data=result,
        message="登录成功",
    )


@router.post("/register")
def register(data: RegistRequest):
    """
    注册
    """
    auth_service.register(db, data)
    return Response.success(message="注册成功")
