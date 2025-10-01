from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_PORT: int
    APP_PORT: int
    MCP_URL: str
    OPENAI_API_KEY: str

    class Config:
        env_file = ".env"

@lru_cache
def get_settings():
    return Settings()
