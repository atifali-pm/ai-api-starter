"""Configuration loaded from environment variables via pydantic-settings."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_env: str = Field(default="development")
    app_port: int = Field(default=8000)
    log_level: str = Field(default="info")

    database_url: str = Field(
        default="postgresql://aiapi:aiapi@localhost:5532/ai_api",
    )

    anthropic_api_key: str | None = Field(default=None)
    openai_api_key: str | None = Field(default=None)


def load_settings() -> Settings:
    """Construct a Settings instance once per process."""
    return Settings()
