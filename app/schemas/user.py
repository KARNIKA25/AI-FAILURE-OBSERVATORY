from uuid import UUID

from pydantic import BaseModel, EmailStr

from app.models.user import UserRole

# -------------------------
# Authentication Schemas
# -------------------------


class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenPayload(BaseModel):
    sub: str | None = None


# -------------------------
# User Schemas
# -------------------------


class UserResponse(BaseModel):
    id: UUID
    full_name: str
    email: EmailStr
    role: UserRole
    is_active: bool
    is_verified: bool

    model_config = {
        "from_attributes": True
    }


class UserUpdate(BaseModel):
    full_name: str
    full_name: str