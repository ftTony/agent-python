from fastapi import APIRouter, Depends
from app.models.user import User
from app.dependencies.auth import get_current_user
from app.schemas.user import UserResponse

router = APIRouter(prefix="/users", tags=["用户管理"])


@router.get("/info")
def get_user_info(current_user: User = Depends(get_current_user)):
    """
    获取当前登录用户的信息
    """
    return {
        "code": 200,
        "message": "获取成功",
        "data": UserResponse.model_validate(current_user).model_dump(),
    }
