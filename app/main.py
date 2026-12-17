from fastapi import FastAPI
from app.api import api
from app.database import Base, engine

Base.metadata.create_all(bind=engine)  # 自动帮我们创建数据库和数据库表

app = FastAPI()
app.include_router(api)


@app.get("/")
def root():
    return {"message": "FastAPI is running!"}
