from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.joinpath(".env").resolve()
# 后端项目的根路径


class Settings(BaseSettings):
    DATABASE_URL: str = "mysql+pymysql://root:qstock123@localhost:3306/lab"
    model_config: SettingsConfigDict = SettingsConfigDict(
        env_file=BASE_DIR / ".env", env_file_encoding="utf-8"
    )


settings = Settings()
