from sqlalchemy import Column, Integer, String, Text, DateTime
from database import Base
from typing import Optional

class Blog_post(Base):
    __tablename__ = "Blog"
    id = Column(Integer(20), Index = True)
    title = Column(String(200), nullable = False, Index = True)
    body = Column(Text, nullable = True)
    created_at = Column(DateTime)