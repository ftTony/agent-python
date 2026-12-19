from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.common.response import Response


class BusinessException(Exception):
    """自定义业务异常类"""

    def __init__(self, message: str = "业务异常", code: int = 500):
        super().__init__(message)
        self.message = message
        self.code = code


async def business_exception_handler(request: Request, exception: BusinessException):
    """自定义业务异常处理器"""
    return JSONResponse(
        status_code=200,
        content=Response.error(
            message=exception.message, code=exception.code
        ).model_dump(),
    )


async def http_exception_handler(request: Request, exception: HTTPException):
    """http异常处理器"""
    detail = exception.detail
    message = detail if isinstance(detail, str) else str(detail)

    return JSONResponse(
        status_code=exception.status_code,
        content=Response.error(
            message=message, code=exception.status_code
        ).model_dump(),
        headers=exception.headers,
    )


async def validation_exception_handler(
    request: Request, exception: RequestValidationError
):
    """参数异常处理器"""
    return JSONResponse(
        status_code=422,
        content=Response.error(message="请求参数校验错误", code=422).model_dump(),
    )


async def global_exception_handler(request: Request, exception: Exception):
    """全局异常处理器"""
    return JSONResponse(
        status_code=500,
        content=Response.error(message="服务器内部错误", code=500).model_dump(),
    )
