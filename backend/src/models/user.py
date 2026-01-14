from sqlmodel import SQLModel, Field
from datetime import datetime, timezone
from typing import Optional
import uuid


class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    name: str


class User(UserBase, table=True):
    """
    User model for the application.
    Represents an authenticated user with id, email, name, and timestamps.
    """
    id: str = Field(default=lambda: str(uuid.uuid4()), primary_key=True)
    email: str = Field(unique=True, index=True)
    name: str
    hashed_password: str = Field(sa_column_kwargs={"nullable": False})
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class UserCreate(UserBase):
    """
    Schema for creating a new user.
    """
    email: str
    name: str
    password: str


class UserRead(UserBase):
    """
    Schema for reading user data.
    """
    id: str
    created_at: datetime
    updated_at: datetime


class UserUpdate(SQLModel):
    """
    Schema for updating user data.
    """
    name: Optional[str] = None
    email: Optional[str] = None