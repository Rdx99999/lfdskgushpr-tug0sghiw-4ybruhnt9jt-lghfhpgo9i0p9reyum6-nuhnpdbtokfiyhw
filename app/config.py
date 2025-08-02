
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    API_PORT: int = int(os.getenv("API_PORT", "5000"))
    CACHE_TTL: int = int(os.getenv("CACHE_TTL", "1800"))

    class Config:
        env_file = ".env"

settings = Settings()
