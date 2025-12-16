"""
Central configuration for AutoOps AI.

Why this exists:
- All environment variables live in one place
- Values are validated at startup
- Prevents runtime surprises in production
"""

from pydantic_settings import BaseSettings
from pydantic import Field


class AppConfig(BaseSettings):
    # Application metadata
    APP_NAME: str = "AutoOps AI"
    ENV: str = Field(default="dev", description="Environment name")

    # API settings
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    # LLM settings (placeholders for now)
    LLM_PROVIDER: str = "openai"
    LLM_MODEL: str = "gpt-4.1-mini"

    class Config:
        env_file = ".env"


# Singleton config object
settings = AppConfig()
