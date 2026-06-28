"""Application configuration"""

from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings from environment variables"""

    # Environment
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"

    # FastAPI
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Meta Watermark Remover"

    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost/meta_watermark_remover"
    DATABASE_ECHO: bool = False

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"

    # Authentication
    SECRET_KEY: str = "dev-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # S3/Object Storage
    S3_ENDPOINT_URL: str = "https://s3.amazonaws.com"
    S3_ACCESS_KEY_ID: str = ""
    S3_SECRET_ACCESS_KEY: str = ""
    S3_BUCKET_NAME: str = "meta-watermark-remover-videos"
    S3_REGION: str = "us-east-1"

    # Upload Configuration
    MAX_VIDEO_DURATION_MINUTES: int = 120
    MAX_UPLOAD_SIZE_MB: int = 5000
    UPLOAD_DIR: str = "./temp/uploads"
    CHUNK_SIZE: int = 1024 * 1024 * 10  # 10MB

    # GPU Configuration
    CUDA_VISIBLE_DEVICES: str = "0"
    USE_MIXED_PRECISION: bool = True
    USE_TENSORRT: bool = True
    BATCH_SIZE: int = 4
    NUM_WORKERS: int = 4

    # ML Models
    DETECTION_MODEL_PATH: str = "/models/detection_model.onnx"
    RESTORATION_MODEL_PATH: str = "/models/restoration_model.onnx"
    DETECTION_CONFIDENCE_THRESHOLD: float = 0.5

    # Processing
    FFMPEG_PATH: str = "ffmpeg"
    FFPROBE_PATH: str = "ffprobe"

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    # Rate Limiting
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD_SECONDS: int = 3600

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
