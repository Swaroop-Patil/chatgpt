"""SQLite-backed settings repository."""

from datetime import UTC, datetime

from apps.backend.app.domain.models import AppSetting
from apps.backend.app.infrastructure.database.sqlite import SQLiteDatabase


class SettingsRepository:
    def __init__(self, database: SQLiteDatabase) -> None:
        self._database = database

    async def set(self, key: str, value: str) -> AppSetting:
        now = datetime.now(UTC)
        async with self._database.connect() as db:
            await db.execute(
                "INSERT INTO settings(key, value, updated_at) VALUES(?, ?, ?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=excluded.updated_at",
                (key, value, now.isoformat()),
            )
            await db.commit()
        return AppSetting(key, value, now)

    async def list(self) -> list[AppSetting]:
        async with self._database.connect() as db:
            rows = await (await db.execute("SELECT * FROM settings ORDER BY key ASC")).fetchall()
        return [AppSetting(row["key"], row["value"], datetime.fromisoformat(row["updated_at"])) for row in rows]
