from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import tasks
from .api import auth
from .api import health
from .database.migrate import create_db_and_tables
import os

# Create all tables
create_db_and_tables()

app = FastAPI(
    title="Todo API",
    description="API for managing tasks in the Todo application",
    version="1.0.0"
)

# Get allowed origins from environment, default to localhost for development
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000").split(",")

# Add CORS middleware with proper configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
app.include_router(auth.router, prefix="/api/v1", tags=["auth"])
app.include_router(health.router, prefix="/api", tags=["health"])