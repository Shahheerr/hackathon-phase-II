from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import Optional
from pydantic import BaseModel
from ..database.session import get_session
from ..models.user import User, UserCreate, UserRead
from ..services.auth import get_user_by_id
from ..middleware.auth import create_access_token, TokenData
from passlib.context import CryptContext
import uuid

router = APIRouter(tags=["auth"])

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/signup", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def signup(
    user_data: UserCreate,
    session: Session = Depends(get_session)
) -> UserRead:
    """
    Create a new user account.

    Args:
        user_data: UserCreate object containing email, name, and password
        session: Database session

    Returns:
        UserRead object with the created user data (excluding password)
    """
    # Check if user already exists
    existing_user = session.exec(
        select(User).where(User.email == user_data.email)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists"
        )

    # Truncate password to 72 bytes to prevent bcrypt ValueError
    password_bytes = user_data.password.encode('utf-8')
    if len(password_bytes) > 72:
        truncated_password = password_bytes[:72].decode('utf-8', errors='ignore')
    else:
        truncated_password = user_data.password

    # Hash the password
    hashed_password = pwd_context.hash(truncated_password)

    # Create new user
    user = User(
        email=user_data.email,
        name=user_data.name,
        hashed_password=hashed_password
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    return user




@router.post("/login")
async def login(
    login_data: LoginRequest,
    session: Session = Depends(get_session)
):
    """
    Authenticate user and return access token.

    Args:
        login_data: LoginRequest object containing email and password
        session: Database session

    Returns:
        Dictionary containing access token and token type
    """
    # Find user by email
    user = session.exec(
        select(User).where(User.email == login_data.email)
    ).first()

    if not user or not pwd_context.verify(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    token_data = {
        "sub": user.id,
        "name": user.name,
        "email": user.email
    }

    access_token = create_access_token(data=token_data)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "name": user.name
        }
    }


@router.post("/logout", status_code=status.HTTP_200_OK)
async def logout():
    """
    Logout user by invalidating their access token.

    Returns:
        Dictionary with success message
    """
    # In a real implementation, you would add the token to a blacklist/revocation list
    # For now, we just return a success message
    return {
        "message": "Successfully logged out"
    }