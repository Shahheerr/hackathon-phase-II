"""
Database migration setup for the Todo application.

This module provides functionality to create database tables based on the defined models.
In a production environment, you would typically use Alembic for database migrations,
but for this implementation we'll use SQLModel's built-in capabilities.
"""

from sqlmodel import SQLModel
from .session import engine
from ..models.task import Task  # Import all models that need tables created
from ..models.user import User  # Import User model for table creation
from ..utils.logging import setup_logging

logger = setup_logging()
logger = logger.getChild(__name__)  # Create a child logger with the module name

def create_db_and_tables():
    """
    Create all database tables based on the SQLModel models.
    This function should be called on application startup.
    """
    logger.info("Creating database tables...")
    SQLModel.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully!")

if __name__ == "__main__":
    create_db_and_tables()