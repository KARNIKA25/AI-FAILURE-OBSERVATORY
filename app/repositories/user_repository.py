from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    # -------------------------
    # Get User by Email
    # -------------------------

    def get_by_email(self, email: str) -> User | None:
        return self.db.query(User).filter(User.email == email).first()

    # -------------------------
    # Get User by ID
    # -------------------------

    def get_by_id(self, user_id) -> User | None:
        return self.db.query(User).filter(User.id == user_id).first()

    # -------------------------
    # Create User
    # -------------------------

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    # -------------------------
    # Update User
    # -------------------------

    def update(self, user: User) -> User:
        self.db.commit()
        self.db.refresh(user)
        return user
