"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for the DocuForge backend."""

    model_config = SettingsConfigDict(env_prefix="DOCUFORGE_", env_file=".env", extra="ignore")

    env: str = "development"
    host: str = "127.0.0.1"
    port: int = 8765
    database_path: Path = Field(default=Path(".docuforge/docuforge.sqlite3"))
    log_level: str = "INFO"
    media_root: Path = Field(default=Path(".docuforge/media"))

    @property
    def database_url(self) -> str:
        return str(self.database_path)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings."""
    settings = Settings()
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)
    settings.media_root.mkdir(parents=True, exist_ok=True)
    return settings
