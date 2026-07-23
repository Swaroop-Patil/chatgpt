"""SQLite-backed project repository."""

from datetime import UTC, datetime
from uuid import uuid4

from apps.backend.app.application.schemas import ProjectCreate
from apps.backend.app.domain.models import Project
from apps.backend.app.infrastructure.database.sqlite import SQLiteDatabase


class ProjectRepository:
    def __init__(self, database: SQLiteDatabase) -> None:
        self._database = database

    async def create(self, payload: ProjectCreate) -> Project:
        now = datetime.now(UTC)
        project = Project(str(uuid4()), payload.name, payload.root_path, now, now)
        async with self._database.connect() as db:
            await db.execute(
                "INSERT INTO projects VALUES (?, ?, ?, ?, ?)",
                (project.id, project.name, project.root_path, now.isoformat(), now.isoformat()),
            )
            await db.commit()
        return project

    async def list(self) -> list[Project]:
        async with self._database.connect() as db:
            rows = await (await db.execute("SELECT * FROM projects ORDER BY updated_at DESC")).fetchall()
        return [
            Project(row["id"], row["name"], row["root_path"], datetime.fromisoformat(row["created_at"]), datetime.fromisoformat(row["updated_at"]))
            for row in rows
        ]
