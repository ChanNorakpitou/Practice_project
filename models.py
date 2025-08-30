from sqlalchemy import Column, Integer, String, Text, DateTime
from database import Base
from typing import Optional

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index = True)
    username = Column(String(50), nullable = False, index = True)
    email = Column(String(50), nullable = False, index = True)
    password = Column(String(255), nullable = False)
    locked_until = Optional[DateTime]

class Blog_post(Base):
    __tablename__ = "Blog"
    id = Column(Integer, primary_key=True, index = True)
    title = Column(String(200), nullable = False, index = True)
    content = Column(Text, nullable = True)
    created_at = Column(DateTime)