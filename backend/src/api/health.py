"""
Health check endpoint for the application.
"""
from fastapi import APIRouter, HTTPException, status
from typing import Dict
from datetime import datetime, timezone

router = APIRouter(tags=["health"])

@router.get("/health", status_code=status.HTTP_200_OK)
async def health_check() -> Dict[str, str]:
    """
    Health check endpoint that returns the status of the application.

    Returns:
        Dictionary with status information
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": "todo-api"
    }