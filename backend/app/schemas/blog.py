from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional

class BlogBase(BaseModel):
    title: str = Field(..., max_length=200, description="Blog title")
    content: str = Field(..., description="Blog content")

class BlogCreate(BlogBase):
    pass

class BlogUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=200, description="Updated blog title")
    content: Optional[str] = Field(None, description="Updated blog content")

class BlogResponse(BlogBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        orm_mode = True