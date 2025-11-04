from pydantic import BaseModel, EmailStr
from typing import Optional
from app.models.user_model import UserRole

# Schema for signup request
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: Optional[UserRole] = UserRole.buyer

# Schema for response
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: UserRole

    class Config:
        from_attributes = True
