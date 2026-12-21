from fastapi import FastAPI
from sqlalchemy import text
from app.database.session import engine

from app.api.router import router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(router)



@app.on_event("startup")
def test_database_connection():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print("✅ PostgreSQL connected successfully!")
    except Exception as e:
        print(f"❌ Database connection failed: {e}")


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to AI Failure Observatory 🚀",
        "version": settings.APP_VERSION,
    }
