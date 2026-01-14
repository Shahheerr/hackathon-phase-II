from sqlmodel import create_engine, Session
from typing import Generator
import os
from urllib.parse import quote_plus

# Get database URL from environment, with a default for development
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_test.db")

# Properly encode the URL to handle special characters
encoded_url = quote_plus(DATABASE_URL)
if encoded_url != DATABASE_URL:
    # If encoding was needed, use the original unencoded URL as the connection string
    # SQLModel/SQLAlchemy handles encoding internally
    pass

# Create the database engine
engine = create_engine(
    DATABASE_URL,
    echo=False,  # Set to True for SQL query logging
    pool_pre_ping=True,  # Verify connections before use
    pool_size=5,
    max_overflow=10,
    pool_recycle=300,  # Recycle connections after 5 minutes
)

def get_session() -> Generator[Session, None, None]:
    """
    Dependency function that provides a SQLModel session.
    This can be used with FastAPI's dependency injection system.
    """
    with Session(engine) as session:
        yield session