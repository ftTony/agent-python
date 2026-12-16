from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.models.user import User
from app.database import Base, engine

Base.metadata.create_all(bind=engine)  # 自动帮我们创建数据库和数据库表

app = FastAPI()
app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "FastAPI is running!"}
