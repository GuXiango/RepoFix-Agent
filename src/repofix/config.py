from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="REPOFIX_",
        extra="ignore",
    )

    api_key: SecretStr | None = None
    base_url: str | None = None
    model_name: str | None = None

    temperature: float = Field(default=0.0, ge=0.0, le=2.0)

    max_steps: int = Field(default=30, gt=0)

    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
