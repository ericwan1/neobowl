from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    email: str | None = None
    google_sub: str | None = None
    username: str


class UserCreate(UserBase):
    hashed_password: str | None = None


class UserUpdate(BaseModel):
    email: str | None = None
    google_sub: str | None = None
    username: str | None = None
    hashed_password: str | None = None


class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
