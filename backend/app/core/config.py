import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

PROJECT_ROOT = Path(__file__).resolve().parents[3]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=str(PROJECT_ROOT / ".env"), extra="ignore")

    PROJECT_NAME: str = "CyberShield Security Operations Platform"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    BASE_DIR: Path = PROJECT_ROOT
    DATASETS_SAMPLE_DIR: Path = PROJECT_ROOT / "datasets" / "samples"
    MODEL_DIR: Path = PROJECT_ROOT / "backend" / "app" / "ml" / "saved_models"
    SQLITE_DB_PATH: Path = PROJECT_ROOT / "backend" / "cybershield.db"
    
    # Secrets / JWT
    JWT_SECRET: str = "cybershield_super_secret_jwt_key_2026_soc"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440 # 24 hours
    
    # Database
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "cybershield_db"
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "postgres"
    DATABASE_URL: Optional[str] = None
    
    # Telegram Bot
    TGCLOUD_TOKEN: Optional[str] = None
    TELEGRAM_BOT_TOKEN: Optional[str] = None
    
    @property
    def sync_database_url(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        # SQLite fallback if PostgreSQL is not configured for test/dev
        if os.getenv("USE_SQLITE", "false").lower() == "true":
            return "sqlite:///./cybershield.db"
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

settings = Settings()
