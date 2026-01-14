"""
Authentication service utilities for the Todo application.

This module provides utility functions for handling authentication-related
operations such as user validation, token management, and session handling.
"""

from typing import Optional
from sqlmodel import Session, select
from ..models.user import User
from ..middleware.auth import verify_token, TokenData
from fastapi import HTTPException, status
from datetime import datetime, timedelta, timezone


def get_user_by_id(session: Session, user_id: str) -> Optional[User]:
    """
    Retrieve a user by their ID from the database.

    Args:
        session: The database session to use for the query
        user_id: The ID of the user to retrieve

    Returns:
        User object if found, None otherwise
    """
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()
    return user


def validate_user_ownership(session: Session, user_id: str, resource_user_id: str) -> bool:
    """
    Validate that a user owns a specific resource.

    This function is used to ensure data isolation between users by checking
    that the authenticated user is the owner of the resource they're trying to access.

    Args:
        session: The database session
        user_id: The ID of the currently authenticated user
        resource_user_id: The ID of the user who owns the resource

    Returns:
        True if the user owns the resource, False otherwise
    """
    return user_id == resource_user_id


def verify_user_access(session: Session, token_data: TokenData, resource_user_id: str) -> bool:
    """
    Verify that the authenticated user has access to a specific resource.

    This function combines token validation with ownership verification to ensure
    that only the owner of a resource can access it.

    Args:
        session: The database session
        token_data: The decoded token data containing user information
        resource_user_id: The ID of the user who owns the resource

    Returns:
        True if the user has access to the resource, False otherwise

    Raises:
        HTTPException: If the user doesn't have access to the resource
    """
    if not validate_user_ownership(session, token_data.user_id, resource_user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to access this resource"
        )
    return True


def get_user_from_token(session: Session, token_data: TokenData) -> User:
    """
    Get the user object from the token data.

    This function retrieves the full user object from the database using the user ID
    contained in the JWT token.

    Args:
        session: The database session
        token_data: The decoded token data containing user information

    Returns:
        User object if found

    Raises:
        HTTPException: If the user is not found in the database
    """
    user = get_user_by_id(session, token_data.user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    return user


def is_token_expired(token_data: TokenData) -> bool:
    """
    Check if the token has expired.

    Args:
        token_data: The decoded token data containing expiration information

    Returns:
        True if the token is expired, False otherwise
    """
    if token_data.exp is None:
        # If no expiration is set, assume it's valid
        return False
    return datetime.now(timezone.utc) > token_data.exp