from pydantic import BaseModel


class Response(BaseModel):
    """统一响应模型"""

    code: int
    message: str
    data: dict | None = None

    @classmethod
    def success(cls, data: dict | None = None, message: str = "操作成功"):
        return cls(code=200, message=message, data=data)

    @classmethod
    def error(cls, message: str = "操作失败", code: int = 400):
        return cls(code=code, message=message, data=None)
