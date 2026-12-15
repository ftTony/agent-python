from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app.database import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = {"comment": "用户信息表"}

    username: Mapped[str] = mapped_column(
        String(50), comment="用户名", nullable=False, unique=True
    )
    name: Mapped[str] = mapped_column(String(50), comment="姓名", nullable=False)
    role: Mapped[str] = mapped_column(
        String(50), comment="用户角色：student 学生，admin 管理员", nullable=False
    )
    email: Mapped[str | None] = mapped_column(
        String(100), comment="邮箱", nullable=True, unique=True
    )
    avatar: Mapped[str | None] = mapped_column(
        String(255), comment="头像", nullable=True, default=None
    )
    status: Mapped[int] = mapped_column(
        comment="用户状态：1 正常，0 禁用", nullable=False, default=0
    )
    password: Mapped[str] = mapped_column(String(255), nullable=False, comment="密码")
