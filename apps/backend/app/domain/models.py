"""Domain entities."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class Project:
    id: str
    name: str
    root_path: str
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class AppSetting:
    key: str
    value: str
    updated_at: datetime
