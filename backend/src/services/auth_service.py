"""
Authentication service module for handling user authentication operations.
"""
from sqlmodel import Session, select
from typing import Optional
from ..models.user import User, UserCreate
from passlib.context import CryptContext
import uuid


class AuthService:
    """
    Service class for handling authentication-related operations.
    """

    def __init__(self):
        """
        Initialize the authentication service with password hashing context.
        """
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    def get_user_by_email(self, email: str, session: Session) -> Optional[User]:
        """
        Retrieve a user by their email address.

        Args:
            email: User's email address
            session: Database session

        Returns:
            User object if found, None otherwise
        """
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()
        return user

    def get_user_by_id(self, user_id: str, session: Session) -> Optional[User]:
        """
        Retrieve a user by their ID.

        Args:
            user_id: User's unique identifier
            session: Database session

        Returns:
            User object if found, None otherwise
        """
        statement = select(User).where(User.id == user_id)
        user = session.exec(statement).first()
        return user

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """
        Verify a plain password against its hashed version.

        Args:
            plain_password: Plain text password to verify
            hashed_password: Hashed password to compare against

        Returns:
            True if passwords match, False otherwise
        """
        return self.pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """
        Generate a hash for the given password.

        Args:
            password: Plain text password

        Returns:
            Hashed password string
        """
        # Truncate password to 72 bytes to prevent bcrypt ValueError
        password_bytes = password.encode('utf-8')
        if len(password_bytes) > 72:
            truncated_password = password_bytes[:72].decode('utf-8', errors='ignore')
        else:
            truncated_password = password

        return self.pwd_context.hash(truncated_password)

    def authenticate_user(self, email: str, password: str, session: Session) -> Optional[User]:
        """
        Authenticate a user by email and password.

        Args:
            email: User's email address
            password: User's plain text password
            session: Database session

        Returns:
            User object if authentication is successful, None otherwise
        """
        user = self.get_user_by_email(email, session)
        if not user or not self.verify_password(password, user.hashed_password):
            return None
        return user

    def create_user(self, user_data: UserCreate, session: Session) -> User:
        """
        Create a new user with the provided data.

        Args:
            user_data: UserCreate object containing user information
            session: Database session

        Returns:
            Created User object
        """
        # Check if user already exists
        existing_user = self.get_user_by_email(user_data.email, session)
        if existing_user:
            raise ValueError("User with this email already exists")

        # Hash the password
        hashed_password = self.get_password_hash(user_data.password)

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


# Create a singleton instance of the auth service
auth_service = AuthService()