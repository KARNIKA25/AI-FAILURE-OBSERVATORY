from collections.abc import Generator

from sqlalchemy.orm import Session

from app.database.session import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI database dependency.
    Creates a database session for each request
    and closes it automatically afterwards.
    """
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
