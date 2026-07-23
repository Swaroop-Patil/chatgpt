"""API DTOs for project and settings workflows."""

from datetime import datetime

from pydantic import BaseModel, Field


class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    root_path: str = Field(min_length=1)


class ProjectRead(ProjectCreate):
    id: str
    created_at: datetime
    updated_at: datetime


class SettingWrite(BaseModel):
    value: str


class SettingRead(SettingWrite):
    key: str
    updated_at: datetime


class HealthRead(BaseModel):
    status: str
    service: str
