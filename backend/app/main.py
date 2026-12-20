from fastapi import FastAPI, HTTPException
from app.api import api
from fastapi.exceptions import RequestValidationError
from app.database import Base, engine
from app.common.exceptions import (
    BusinessException,
    business_exception_handler,
    http_exception_handler,
    validation_exception_handler,
    global_exception_handler,
)
from starlette.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)  # 自动帮我们创建数据库和数据库表

app = FastAPI()
app.include_router(api)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(BusinessException, business_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
# 全局异常处理器，捕获所有未处理的异常,必须放在最后面
app.add_exception_handler(Exception, global_exception_handler)


@app.get("/")
def root():
    return {"message": "FastAPI is running!"}
