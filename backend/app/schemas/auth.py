from pydantic import BaseModel, Field
from typing import Optional

class Token(BaseModel):
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")

class TokenData(BaseModel):
    username: Optional[str] = Field(None, description="Username from token")

class LoginRequest(BaseModel):
    username: str = Field(..., description="Username for login")
    password: str = Field(..., min_length=8, description="User password")