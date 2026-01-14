"""
JWT token validation and verification middleware for FastAPI applications.
"""
from fastapi import HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Optional
import os
from sqlmodel import Session
from ..database.session import get_session
from ..services.auth_service import auth_service
from ..models.user import User


class JWTBearer(HTTPBearer):
    """
    JWT Bearer token authentication middleware.
    """

    def __init__(self, auto_error: bool = True):
        """
        Initialize the JWT Bearer middleware.

        Args:
            auto_error: Whether to automatically raise HTTPException on auth failure
        """
        super(JWTBearer, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        """
        Validate the JWT token in the request.

        Args:
            request: FastAPI request object

        Returns:
            User object if token is valid, raises HTTPException otherwise
        """
        credentials: Optional[HTTPAuthorizationCredentials] = await super(JWTBearer, self).__call__(request)

        if credentials:
            if not credentials.scheme == "Bearer":
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Invalid authentication scheme."
                )
            token = credentials.credentials
            return await self.verify_jwt_token(token)
        else:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Invalid authorization code."
            )

    async def verify_jwt_token(self, token: str) -> User:
        """
        Verify the JWT token and return the associated user.

        Args:
            token: JWT token string

        Returns:
            User object if token is valid, raises HTTPException otherwise
        """
        try:
            # Decode the token
            payload = jwt.decode(
                token,
                os.getenv("JWT_SECRET_KEY", "your-default-secret-key"),
                algorithms=[os.getenv("JWT_ALGORITHM", "HS256")]
            )

            user_id: str = payload.get("sub")
            if user_id is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Could not validate credentials"
                )

            # Get user from database
            from ..database.session import get_session
            with get_session() as session:
                user = auth_service.get_user_by_id(user_id, session)
                if user is None:
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="User not found"
                    )
                return user

        except JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Authentication error: {str(e)}"
            )


# Create an instance of the JWT Bearer middleware
jwt_bearer = JWTBearer()