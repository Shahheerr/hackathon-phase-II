from sqlmodel import SQLModel, Field, Column
from typing import Optional
from datetime import datetime, timezone
import uuid
from sqlalchemy import String


class TaskBase(SQLModel):
    """Base model containing common fields for Task"""
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)


class Task(TaskBase, table=True):
    """Task model for database persistence with user isolation"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(sa_column=Column(String, index=True))  # Foreign key to User.id from Better Auth
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        json_encoders = {
            uuid.UUID: str
        }


class TaskCreate(TaskBase):
    """Schema for creating new tasks"""
    title: str = Field(min_length=1, max_length=200)


class TaskUpdate(SQLModel):
    """Schema for partial task updates"""
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None)
    completed: Optional[bool] = Field(default=None)


class TaskRead(TaskBase):
    """Schema for reading tasks with additional metadata"""
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime