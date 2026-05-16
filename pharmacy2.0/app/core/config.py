from pydantic_settings import BaseSettings
from typing import Optional, List
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
  # API Setting
  API_V1_STR: str = "/api/v1"
  PROJECT_NAME: str = "pharmacy2.0"

  # Database
  DATABASE_URL: str = os.environ.get("DATABASE_URL", "postgresql+asyncpg://user:pharmacy@localhost/pharmacy2")

  # Security
  SECRET_KEY: str = os.environ.get("SECRET_KEY", "")
  ALGORITHM: str = "HS256"
  ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

  # CORS
  CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]

  # Email Setting
  SMTP_HOST: str = os.environ.get("SMTP_HOST", "smtp.gmail.com")
  SMTP_PORT: str = int(os.environ.get("SMTP_PORT", 587))
  SMTP_USER: str = os.environ.get("SMTP_USER", "")
  SMTP_PASSWORD: str = os.environ.get("SMTP_PASSWORD", "")

  # SMS
  TWILIO_ACCOUNT_SID: str = os.environ.get("TWILIO_ACCOUNT_SID", "")
  TWILIO_AUTH_TOKEN: str = os.environ.get("TWILIO_AUTH_TOKEN", "")
  TWILIO_NUMBER: str = os.environ.get("TWILIO_NUMBER", "")

  # AI/ML Settings
  OPENAPI_API_KEY: str = os.environ.get("OPENAPI_API_KEY", "")
  GOOGLE_API_KEY: str = os.environ.get("GOOGLE_API_KEY", "")
  GOOGLE_API_SECRET: str = os.environ.get("GOOGLE_API_SECRET", "")

  # Redis for caching
  REDIS_URL: str = os.environ.get("REDIS_URL", "redis://redis:6379")

  # File upload
  MAX_UPLOAD_SIZE: int = int(os.environ.get("MAX_UPLOAD_SIZE", 10 * 1024 * 1024))

settings = Settings()



