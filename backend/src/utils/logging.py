import logging
import sys
from datetime import datetime, timezone
from typing import Any, Dict, Optional
import json
from fastapi import Request
from pydantic import BaseModel


class LogRecord(BaseModel):
    """
    Standardized log record structure for the application
    """
    timestamp: str
    level: str
    message: str
    module: Optional[str] = None
    function: Optional[str] = None
    user_id: Optional[str] = None
    request_id: Optional[str] = None
    extra: Optional[Dict[str, Any]] = None


class JSONFormatter(logging.Formatter):
    """
    Custom JSON formatter for structured logging
    """
    def format(self, record: logging.LogRecord) -> str:
        log_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Add exception info if present
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)

        # Add extra fields if present
        if hasattr(record, 'user_id'):
            log_entry["user_id"] = record.user_id
        if hasattr(record, 'request_id'):
            log_entry["request_id"] = record.request_id
        if hasattr(record, 'extra'):
            log_entry["extra"] = record.extra

        return json.dumps(log_entry)


def setup_logging(level: str = "INFO") -> logging.Logger:
    """
    Set up the application logger with JSON formatting

    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger("todo_app")
    logger.setLevel(getattr(logging, level.upper()))

    # Avoid adding multiple handlers if logger already configured
    if logger.handlers:
        return logger

    # Create JSON formatter
    formatter = JSONFormatter()

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger


def log_api_request(
    logger: logging.Logger,
    request: Request,
    user_id: Optional[str] = None,
    extra: Optional[Dict[str, Any]] = None
) -> None:
    """
    Log an incoming API request

    Args:
        logger: The configured logger instance
        request: The FastAPI request object
        user_id: Optional user ID for authenticated requests
        extra: Optional additional data to log
    """
    logger.info(
        f"API request: {request.method} {request.url.path}",
        extra={
            "user_id": user_id,
            "method": request.method,
            "path": request.url.path,
            "user_agent": request.headers.get("user-agent"),
            "extra": extra
        }
    )


def log_api_response(
    logger: logging.Logger,
    request: Request,
    status_code: int,
    user_id: Optional[str] = None,
    extra: Optional[Dict[str, Any]] = None
) -> None:
    """
    Log an API response

    Args:
        logger: The configured logger instance
        request: The FastAPI request object
        status_code: HTTP status code of the response
        user_id: Optional user ID for authenticated requests
        extra: Optional additional data to log
    """
    logger.info(
        f"API response: {request.method} {request.url.path} -> {status_code}",
        extra={
            "user_id": user_id,
            "method": request.method,
            "path": request.url.path,
            "status_code": status_code,
            "extra": extra
        }
    )


def log_error(
    logger: logging.Logger,
    message: str,
    user_id: Optional[str] = None,
    error: Optional[Exception] = None,
    extra: Optional[Dict[str, Any]] = None
) -> None:
    """
    Log an error with optional exception info

    Args:
        logger: The configured logger instance
        message: Error message
        user_id: Optional user ID associated with the error
        error: Optional exception object
        extra: Optional additional data to log
    """
    logger.error(
        message,
        extra={
            "user_id": user_id,
            "error_type": type(error).__name__ if error else None,
            "extra": extra
        },
        exc_info=error
    )


def log_task_operation(
    logger: logging.Logger,
    operation: str,
    user_id: str,
    task_id: Optional[str] = None,
    extra: Optional[Dict[str, Any]] = None
) -> None:
    """
    Log a task-related operation

    Args:
        logger: The configured logger instance
        operation: Description of the operation (e.g., "create", "update", "delete")
        user_id: ID of the user performing the operation
        task_id: Optional task ID involved in the operation
        extra: Optional additional data to log
    """
    logger.info(
        f"Task operation: {operation} for user {user_id}",
        extra={
            "user_id": user_id,
            "task_id": task_id,
            "operation": operation,
            "extra": extra
        }
    )