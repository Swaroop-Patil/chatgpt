"""Project application service."""

from apps.backend.app.application.schemas import ProjectCreate
from apps.backend.app.domain.models import Project
from apps.backend.app.infrastructure.repositories.projects import ProjectRepository


class ProjectService:
    def __init__(self, repository: ProjectRepository) -> None:
        self._repository = repository

    async def create_project(self, payload: ProjectCreate) -> Project:
        return await self._repository.create(payload)

    async def list_projects(self) -> list[Project]:
        return await self._repository.list()
