"""Settings application service."""

from apps.backend.app.domain.models import AppSetting
from apps.backend.app.infrastructure.repositories.settings import SettingsRepository


class SettingsService:
    def __init__(self, repository: SettingsRepository) -> None:
        self._repository = repository

    async def set_setting(self, key: str, value: str) -> AppSetting:
        return await self._repository.set(key, value)

    async def list_settings(self) -> list[AppSetting]:
        return await self._repository.list()
