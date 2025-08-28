from datetime import datetime
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class UserBase(BaseModel):
    name: str = Field(..., max_length= 50, description= "Username")
    email: EmailStr = Field(..., max_length= 50, description= "User's email")

class UserCreate(BaseModel):
    email: EmailStr = Field(..., max_length= 50, description= "User's email for creating account")
    password: str = Field(..., min_length= 8, description= "User's password")

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length= 50)
    email: Optional[str] = Field(None, max_length=50)

class UserRespone(BaseModel):
    id: int
    failed_login_attempts: int
    last_login: Optional[datetime]
    created_at: datetime
    updated_at: Optional[datetime]

class UserPasswordReset(BaseModel):
    email: EmailStr = Field(..., description= "User's email for password change")

class UserPasswordChange:
    current_password: str = Field(..., description= "Current password")
    new_password: str = Field(..., min_length= 8, description= "New Password")