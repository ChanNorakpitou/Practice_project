from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, func
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer(20), index = True)
    username = Column(String(50), nullable = False, Index = True)
    email = Column(String(50), nullable = False, Index = True)
    password = Column(String(255), nullable = False)

class Blog_post(Base):
    __tablename__ = "Blog"
    id = Column(Integer(20), Index = True)
    title = Column(String(200), nullable = False, Index = True)
    body = Column(Text, nullable = True)
    created_at = Column(DateTime)


