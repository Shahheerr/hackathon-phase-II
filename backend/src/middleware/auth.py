from fastapi import HTTPException, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
import jwt
import os
from datetime import datetime, timedelta, timezone
from pydantic import BaseModel

# Initialize security scheme for JWT
security = HTTPBearer()

# Get the JWT secret from environment variables
JWT_SECRET = os.getenv("BETTER_AUTH_SECRET", "your-default-jwt-secret-for-development")
ALGORITHM = "HS256"

class TokenData(BaseModel):
    """
    Data structure for decoded JWT token information
    """
    user_id: str
    username: Optional[str] = None
    exp: Optional[datetime] = None

def verify_token(token: str) -> TokenData:
    """
    Verify and decode a JWT token, returning the user information.

    Args:
        token: The JWT token string to verify

    Returns:
        TokenData: Contains user_id and other token information

    Raises:
        HTTPException: If the token is invalid or expired
    """
    try:
        # Decode the token using the secret and algorithm
        payload = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])

        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Could not validate credentials: Missing user ID"
            )

        # Check if token is expired
        exp = payload.get("exp")
        if exp and datetime.fromtimestamp(exp) < datetime.now(timezone.utc):
            raise HTTPException(
                status_code=401,
                detail="Token has expired"
            )

        token_data = TokenData(
            user_id=user_id,
            username=payload.get("name"),
            exp=datetime.fromtimestamp(exp) if exp else None
        )
        return token_data

    except jwt.exceptions.InvalidSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials: Invalid token signature"
        )
    except jwt.exceptions.DecodeError:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials: Invalid token format"
        )
    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=f"Could not validate credentials: {str(e)}"
        )

async def get_current_user(
    request: Request,
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(HTTPBearer(auto_error=False))
) -> TokenData:
    """
    Dependency function to get the current authenticated user.
    
    Supports two authentication methods:
    1. X-User-Id header from trusted Next.js proxy
    2. JWT Bearer token in Authorization header
    
    Args:
        request: The FastAPI request object
        credentials: Optional HTTP authorization credentials

    Returns:
        TokenData: Contains information about the authenticated user
    """
    # First check for X-User-Id header from trusted Next.js proxy
    user_id = request.headers.get("X-User-Id")
    if user_id:
        return TokenData(user_id=user_id)
    
    # Fallback to JWT authentication
    if credentials:
        token = credentials.credentials
        return verify_token(token)
    
    raise HTTPException(
        status_code=401,
        detail="Not authenticated"
    )

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a new JWT access token.

    Args:
        data: The data to include in the token (typically user information)
        expires_delta: Optional expiration time for the token

    Returns:
        str: The encoded JWT token
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        # Default to 24 hour expiration as per session management requirements
        expire = datetime.now(timezone.utc) + timedelta(hours=24)

    to_encode.update({"exp": expire.timestamp()})

    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
    return encoded_jwt