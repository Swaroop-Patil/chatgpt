"""HTTP API routes."""

from fastapi import APIRouter, Depends

from apps.backend.app.application.schemas import HealthRead, ProjectCreate, ProjectRead, SettingRead, SettingWrite
from apps.backend.app.services.projects import ProjectService
from apps.backend.app.services.settings import SettingsService
from apps.backend.app.api.dependencies import get_project_service, get_settings_service

router = APIRouter()


@router.get("/health", response_model=HealthRead)
async def health() -> HealthRead:
    return HealthRead(status="ok", service="docuforge-backend")


@router.get("/projects", response_model=list[ProjectRead])
async def list_projects(service: ProjectService = Depends(get_project_service)):
    return await service.list_projects()


@router.post("/projects", response_model=ProjectRead, status_code=201)
async def create_project(payload: ProjectCreate, service: ProjectService = Depends(get_project_service)):
    return await service.create_project(payload)


@router.get("/settings", response_model=list[SettingRead])
async def list_settings(service: SettingsService = Depends(get_settings_service)):
    return await service.list_settings()


@router.put("/settings/{key}", response_model=SettingRead)
async def set_setting(key: str, payload: SettingWrite, service: SettingsService = Depends(get_settings_service)):
    return await service.set_setting(key, payload.value)
