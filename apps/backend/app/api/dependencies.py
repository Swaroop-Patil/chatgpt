"""Dependency injection providers for FastAPI."""

from functools import lru_cache

from apps.backend.app.core.config import get_settings
from apps.backend.app.infrastructure.database.sqlite import SQLiteDatabase
from apps.backend.app.infrastructure.repositories.projects import ProjectRepository
from apps.backend.app.infrastructure.repositories.settings import SettingsRepository
from apps.backend.app.services.projects import ProjectService
from apps.backend.app.services.settings import SettingsService


@lru_cache(maxsize=1)
def get_database() -> SQLiteDatabase:
    return SQLiteDatabase(get_settings())


def get_project_service() -> ProjectService:
    return ProjectService(ProjectRepository(get_database()))


def get_settings_service() -> SettingsService:
    return SettingsService(SettingsRepository(get_database()))
