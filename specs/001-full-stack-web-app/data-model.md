# Data Model: Full-Stack Web Application

**Feature**: 001-full-stack-web-app
**Date**: 2026-01-05
**Author**: Claude Code

## Overview

This document defines the data models for the Full-Stack Web Application, including the SQLModel entities for the database and their relationships. The models follow the requirements from the specification with strict user data isolation through a multi-tenant approach.

## Entity Models

### User Model

The User model is managed by Better Auth system and contains user identity information. For reference purposes only - actual implementation handled by Better Auth.

```python
# This model is managed by Better Auth - shown for reference
class User(SQLModel, table=True):
    id: str = Field(default=None, primary_key=True)
    email: str = Field(sa_column=Column(String, unique=True, index=True))
    name: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

### Task Model

The Task model represents a user's to-do item with properties as specified in the feature requirements.

```python
from sqlmodel import SQLModel, Field, Column
from typing import Optional
from datetime import datetime
import uuid

class TaskBase(SQLModel):
    """Base model containing common fields for Task"""
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)

class Task(TaskBase, table=True):
    """Task model for database persistence with user isolation"""
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: str = Field(index=True)  # Foreign key to User.id from Better Auth
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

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
    id: uuid.UUID
    user_id: str
    created_at: datetime
    updated_at: datetime
```

## Database Schema Design

### Tables

#### tasks table
- `id`: UUID (Primary Key, default: uuid_generate_v4())
- `user_id`: VARCHAR (Foreign Key/Index, references Better Auth user.id)
- `title`: VARCHAR(200) (NOT NULL)
- `description`: TEXT (NULLABLE)
- `completed`: BOOLEAN (default: false)
- `created_at`: TIMESTAMP (default: current_timestamp)
- `updated_at`: TIMESTAMP (default: current_timestamp)

### Indexes
- Primary Key: `id`
- Foreign Key Index: `user_id` (for efficient user-based filtering)
- Composite Index: None required initially (can add based on query patterns)

## Relationships

### User-Task Relationship
- One-to-Many: One User can have many Tasks
- Relationship: `Task.user_id` references `User.id` (managed by Better Auth)
- Constraint: All queries must filter by `user_id` to ensure data isolation

## API Contract Models

### Request/Response Models

#### Task Creation
```python
class CreateTaskRequest(TaskCreate):
    """Request model for creating tasks"""
    pass

class CreateTaskResponse(TaskRead):
    """Response model for created tasks"""
    message: str = "Task created successfully"
```

#### Task Retrieval
```python
class GetTasksResponse(SQLModel):
    """Response model for retrieving multiple tasks"""
    tasks: List[TaskRead]
    total: int
    page: int
    limit: int
```

#### Task Update
```python
class UpdateTaskRequest(TaskUpdate):
    """Request model for updating tasks"""
    pass

class UpdateTaskResponse(TaskRead):
    """Response model for updated tasks"""
    message: str = "Task updated successfully"
```

#### Task Deletion
```python
class DeleteTaskResponse(SQLModel):
    """Response model for task deletion"""
    message: str = "Task deleted successfully"
    deleted_id: uuid.UUID
```

## Validation Rules

### Task Validation
- `title`: Required, 1-200 characters
- `description`: Optional, no length limit
- `completed`: Boolean, default false
- `user_id`: Required, must match authenticated user
- `id`: Auto-generated UUID

### Data Integrity
- All tasks must have a valid `user_id` that matches the authenticated user
- Creation and update timestamps are automatically managed
- Soft delete not implemented (hard delete only)

## Security Constraints

### Data Isolation
- Every query must include `WHERE user_id = authenticated_user_id` clause
- No cross-user data access is permitted
- API endpoints must validate that the authenticated user owns the requested resource

### Access Control
- Users can only create tasks for themselves
- Users can only read, update, or delete their own tasks
- Unauthorized access attempts must return 401/403 errors

## Migration Strategy

### Initial Schema Creation
1. Create the `tasks` table with all required columns
2. Set up indexes for efficient querying
3. Establish foreign key relationship (conceptual, as User is managed by Better Auth)
4. Set up row-level security (if needed) to enforce data isolation

### Future Extensions
- Add soft-delete capability if needed
- Add additional indexes based on query patterns
- Add full-text search capabilities for task titles/descriptions