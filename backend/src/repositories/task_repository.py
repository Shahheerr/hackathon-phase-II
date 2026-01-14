from typing import List, Optional
from sqlmodel import Session, select, and_
from sqlalchemy import func
import uuid
from ..models.task import Task, TaskCreate, TaskUpdate


class TaskRepository:
    """
    Repository class for handling Task database operations with user isolation.

    This class implements the repository pattern to provide a clean abstraction
    layer between the service layer and the database operations. It ensures
    that all operations respect user isolation by filtering based on user_id.
    """

    def create_task(self, session: Session, task: TaskCreate, user_id: str) -> Task:
        """
        Create a new task for the specified user.

        Args:
            session: Database session
            task: TaskCreate object containing the task data
            user_id: ID of the user creating the task

        Returns:
            Created Task object
        """
        # Create Task directly with all required fields including user_id
        db_task = Task(
            title=task.title,
            description=task.description,
            completed=task.completed if hasattr(task, 'completed') and task.completed is not None else False,
            user_id=user_id
        )
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        return db_task

    def get_tasks_by_user(self, session: Session, user_id: str, offset: int = 0, limit: int = 20,
                         completed: Optional[bool] = None, sort_by: str = "created_at", order: str = "desc") -> List[Task]:
        """
        Retrieve all tasks for a specific user with optional filtering and pagination.

        Args:
            session: Database session
            user_id: ID of the user whose tasks to retrieve
            offset: Number of records to skip for pagination
            limit: Maximum number of records to return
            limit: Maximum number of records to return
            completed: Optional filter for completed status
            sort_by: Field to sort by (default: "created_at")
            order: Sort order ("asc" or "desc", default: "desc")

        Returns:
            List of Task objects belonging to the user
        """
        query = select(Task).where(Task.user_id == user_id)

        if completed is not None:
            query = query.where(Task.completed == completed)

        # Apply sorting
        if hasattr(Task, sort_by):
            sort_column = getattr(Task, sort_by)
            if order.lower() == "desc":
                query = query.order_by(sort_column.desc())
            else:
                query = query.order_by(sort_column.asc())
        else:
            # Default sort if invalid column
            query = query.order_by(Task.created_at.desc())

        query = query.offset(offset).limit(limit)

        tasks = session.exec(query).all()
        return tasks

    def get_task_by_id_and_user(self, session: Session, task_id: str, user_id: str) -> Optional[Task]:
        """
        Retrieve a specific task by ID for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to retrieve
            user_id: ID of the user who owns the task

        Returns:
            Task object if found and owned by user, None otherwise
        """
        # Ensure task_id is used as a string for comparison
        search_id = str(task_id) if not isinstance(task_id, str) else task_id

        statement = select(Task).where(
            and_(Task.id == search_id, Task.user_id == user_id)
        )
        task = session.exec(statement).first()
        return task

    def update_task(self, session: Session, task_id: str, user_id: str,
                   task_update: TaskUpdate) -> Optional[Task]:
        """
        Update a specific task for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to update
            user_id: ID of the user who owns the task
            task_update: TaskUpdate object with fields to update

        Returns:
            Updated Task object if successful, None if task not found or not owned by user
        """
        db_task = self.get_task_by_id_and_user(session, task_id, user_id)
        if not db_task:
            return None

        # Update only the fields that are provided in the update object
        update_data = task_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)

        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        return db_task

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
        db_task = self.get_task_by_id_and_user(session, task_id, user_id)
        if not db_task:
            return False

        session.delete(db_task)
        session.commit()
        return True

    def get_task_count_by_user(self, session: Session, user_id: str,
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
        query = select(func.count(Task.id)).where(Task.user_id == user_id)

        if completed is not None:
            query = query.where(Task.completed == completed)

        count = session.exec(query).one()
        return count