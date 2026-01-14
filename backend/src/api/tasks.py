from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List, Optional
from ..database.session import get_session
from ..models.task import TaskCreate, TaskRead, TaskUpdate
from ..services.task_service import TaskService
from ..middleware.auth import get_current_user, TokenData

router = APIRouter(tags=["tasks"])


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    task: TaskCreate,
    current_user: TokenData = Depends(get_current_user),
    session: Session = Depends(get_session)
) -> TaskRead:
    """
    Create a new task for the authenticated user.

    Args:
        task: TaskCreate object containing the task data
        current_user: The currently authenticated user (from JWT token)
        session: Database session

    Returns:
        TaskRead object with the created task data
    """
    # Initialize the task service
    task_service = TaskService()

    # Create the task for the authenticated user
    created_task = task_service.create_task(session, task, current_user.user_id)

    return created_task


@router.get("/", response_model=dict)  # Using dict to match the expected response format
async def get_tasks(
    current_user: TokenData = Depends(get_current_user),
    session: Session = Depends(get_session),
    offset: int = 0,
    limit: int = 20,
    completed: Optional[bool] = None,
    sort_by: str = "created_at",
    order: str = "desc",
    search: Optional[str] = None
) -> dict:
    """
    Retrieve all tasks for the authenticated user with optional filtering and pagination.

    Args:
        current_user: The currently authenticated user (from JWT token)
        session: Database session
        offset: Number of records to skip for pagination
        limit: Maximum number of records to return
        completed: Optional filter for completed status
        search: Optional search term for title and description

    Returns:
        Dictionary containing tasks, total count, and pagination info
    """
    # Initialize the task service
    task_service = TaskService()

    # Get tasks for the authenticated user
    tasks = task_service.get_tasks(session, current_user.user_id, offset, limit, completed, sort_by, order)

    # Get total count of tasks for the user
    total = task_service.get_task_count(session, current_user.user_id, completed)

    return {
        "success": True,
        "data": {
            "tasks": tasks,
            "total": total,
            "limit": limit,
            "offset": offset
        },
        "message": "Tasks retrieved successfully"
    }


@router.get("/{task_id}", response_model=dict)
async def get_task(
    task_id: str,
    current_user: TokenData = Depends(get_current_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Retrieve a specific task by ID for the authenticated user.

    Args:
        task_id: ID of the task to retrieve
        current_user: The currently authenticated user (from JWT token)
        session: Database session

    Returns:
        Dictionary containing the task data
    """
    # Initialize the task service
    task_service = TaskService()

    # Get the specific task for the authenticated user
    task = task_service.get_task_by_id(session, task_id, current_user.user_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or you don't have permission to access it"
        )

    return {
        "success": True,
        "data": task,
        "message": "Task retrieved successfully"
    }


@router.patch("/{task_id}", response_model=dict)
async def update_task(
    task_id: str,
    task_update: TaskUpdate,
    current_user: TokenData = Depends(get_current_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Update a specific task by ID for the authenticated user.

    Args:
        task_id: ID of the task to update
        task_update: TaskUpdate object with fields to update
        current_user: The currently authenticated user (from JWT token)
        session: Database session

    Returns:
        Dictionary containing the updated task data
    """
    # Initialize the task service
    task_service = TaskService()

    # Update the task for the authenticated user
    updated_task = task_service.update_task(session, task_id, current_user.user_id, task_update)

    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or you don't have permission to update it"
        )

    return {
        "success": True,
        "data": updated_task,
        "message": "Task updated successfully"
    }


@router.delete("/{task_id}", response_model=dict)
async def delete_task(
    task_id: str,
    current_user: TokenData = Depends(get_current_user),
    session: Session = Depends(get_session)
) -> dict:
    """
    Delete a specific task by ID for the authenticated user.

    Args:
        task_id: ID of the task to delete
        current_user: The currently authenticated user (from JWT token)
        session: Database session

    Returns:
        Dictionary confirming the deletion
    """
    # Initialize the task service
    task_service = TaskService()

    # Delete the task for the authenticated user
    success = task_service.delete_task(session, task_id, current_user.user_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or you don't have permission to delete it"
        )

    return {
        "success": True,
        "data": {
            "deleted_id": task_id
        },
        "message": "Task deleted successfully"
    }