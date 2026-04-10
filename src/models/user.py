from uuid import UUID

from pydantic import ConfigDict

from src.models.base import BaseAudit, BaseModelWithConfig


class UserCreate(BaseModelWithConfig):
    first_name: str
    last_name: str
    username: str
    email: str


class UserUpdate(BaseModelWithConfig):
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    email: str | None = None
    is_active: bool | None = None


class User(UserCreate, BaseAudit):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    is_active: bool
