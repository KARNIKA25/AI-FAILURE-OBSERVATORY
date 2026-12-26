from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate
from app.security.hashing import hash_password, verify_password


class AuthService:
    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    # -------------------------
    # Register User
    # -------------------------

    def register_user(self, user_data: UserCreate) -> User:
        existing_user = self.repository.get_by_email(user_data.email)

        if existing_user:
            raise ValueError("Email is already registered.")

        user = User(
            full_name=user_data.full_name,
            email=user_data.email,
            password_hash=hash_password(user_data.password),
        )

        return self.repository.create(user)

    # -------------------------
    # Login
    # -------------------------

    def authenticate_user(
        self,
        email: str,
        password: str,
    ) -> User | None:

        user = self.repository.get_by_email(email)

        if not user:
            return None

        if not verify_password(password, user.password_hash):
            return None

        return user

    # -------------------------
    # Update Profile
    # -------------------------

    def update_profile(
        self,
        current_user: User,
        user_data: UserUpdate,
    ) -> User:

        existing_user = self.repository.get_by_email(user_data.email)

      

        if existing_user and existing_user.id != current_user.id:
            raise ValueError("Email is already in use.")

        current_user.full_name = user_data.full_name
        current_user.email = user_data.email

        return self.repository.update(current_user)
