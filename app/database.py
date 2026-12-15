from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column
from sqlalchemy import create_engine, DateTime
from app.config import settings
from datetime import datetime

engine = create_engine(settings.DATABASE_URL)

# 数据库session会话的连接工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False)


def get_db():
    db = SessionLocal(bind=engine)
    try:
        yield db
    finally:
        db.close()


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True, comment="主键id"
    )
    create_time: Mapped[datetime] = mapped_column(
        DateTime, comment="创建时间", default=datetime.now
    )
    update_time: Mapped[datetime] = mapped_column(
        DateTime, onupdate=datetime.now, comment="更新时间", default=datetime.now
    )
