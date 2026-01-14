from typing import List, Optional
from sqlmodel import Session
from ..models.task import Task, TaskCreate, TaskUpdate, TaskRead
from ..repositories.task_repository import TaskRepository
from fastapi import HTTPException, status


class TaskService:
    """
    Service class for handling Task business logic.

    This class implements the business logic layer for task operations,
    coordinating between the API layer and the repository layer.
    It ensures that all operations follow the business rules and
    maintain data integrity.
    """

    def __init__(self):
        self.repository = TaskRepository()

    def create_task(self, session: Session, task: TaskCreate, user_id: str) -> TaskRead:
        """
        Create a new task for the specified user.

        Args:
            session: Database session
            task: TaskCreate object containing the task data
            user_id: ID of the user creating the task

        Returns:
            TaskRead object with the created task data

        Raises:
            HTTPException: If there's an error during creation
        """
        try:
            db_task = self.repository.create_task(session, task, user_id)
            return TaskRead.from_orm(db_task) if hasattr(TaskRead, 'from_orm') else TaskRead.model_validate(db_task)
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating task: {str(e)}"
            )

    def get_tasks(self, session: Session, user_id: str, offset: int = 0, limit: int = 20,
                 completed: Optional[bool] = None, sort_by: str = "created_at", order: str = "desc") -> List[TaskRead]:
        """
        Retrieve all tasks for a specific user with optional filtering and pagination.

        Args:
            session: Database session
            user_id: ID of the user whose tasks to retrieve
            offset: Number of records to skip for pagination
            limit: Maximum number of records to return
            limit: Maximum number of records to return
            completed: Optional filter for completed status
            sort_by: Field to sort by
            order: Sort order ("asc" or "desc")

        Returns:
            List of TaskRead objects belonging to the user
        """
        try:
            tasks = self.repository.get_tasks_by_user(session, user_id, offset, limit, completed, sort_by, order)
            return [TaskRead.from_orm(task) if hasattr(TaskRead, 'from_orm') else TaskRead.model_validate(task) for task in tasks]
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error retrieving tasks: {str(e)}"
            )

    def get_task_by_id(self, session: Session, task_id: str, user_id: str) -> Optional[TaskRead]:
        """
        Retrieve a specific task by ID for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to retrieve
            user_id: ID of the user who owns the task

        Returns:
            TaskRead object if found and owned by user, None otherwise
        """
        try:
            task = self.repository.get_task_by_id_and_user(session, task_id, user_id)
            if not task:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found or you don't have permission to access it"
                )
            return TaskRead.from_orm(task) if hasattr(TaskRead, 'from_orm') else TaskRead.model_validate(task)
        except HTTPException:
            # Re-raise HTTP exceptions as they are
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error retrieving task: {str(e)}"
            )

    def update_task(self, session: Session, task_id: str, user_id: str,
                   task_update: TaskUpdate) -> Optional[TaskRead]:
        """
        Update a specific task for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to update
            user_id: ID of the user who owns the task
            task_update: TaskUpdate object with fields to update

        Returns:
            Updated TaskRead object if successful, None if task not found or not owned by user
        """
        try:
            # Check if the task exists and belongs to the user
            existing_task = self.repository.get_task_by_id_and_user(session, task_id, user_id)
            if not existing_task:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found or you don't have permission to update it"
                )

            # Update the task
            updated_task = self.repository.update_task(session, task_id, user_id, task_update)
            if not updated_task:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task could not be updated"
                )

            return TaskRead.from_orm(updated_task) if hasattr(TaskRead, 'from_orm') else TaskRead.model_validate(updated_task)
        except HTTPException:
            # Re-raise HTTP exceptions as they are
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error updating task: {str(e)}"
            )

    def delete_task(self, session: Session, task_id: str, user_id: str) -> bool:
        """
        Delete a specific task for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to delete
            user_id: ID of the user who owns the task

        Returns:
            True if task was deleted, False if task not found or not owned by user
        """
        try:
            success = self.repository.delete_task(session, task_id, user_id)
            if not success:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Task not found or you don't have permission to delete it"
                )
            return True
        except HTTPException:
            # Re-raise HTTP exceptions as they are
            raise
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error deleting task: {str(e)}"
            )

    def get_task_count(self, session: Session, user_id: str,
                      completed: Optional[bool] = None) -> int:
        """
        Get the total count of tasks for a specific user with optional filtering.

        Args:
            session: Database session
            user_id: ID of the user whose task count to retrieve
            completed: Optional filter for completed status

        Returns:
            Number of tasks matching the criteria
        """
        try:
            count = self.repository.get_task_count_by_user(session, user_id, completed)
            return count
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error counting tasks: {str(e)}"
            )