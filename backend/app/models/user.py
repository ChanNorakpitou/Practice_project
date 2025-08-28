from sqlalchemy import Column, Integer, String, Text, DateTime
from database import Base
from typing import Optional

class User(Base):
    __tablename__ = "users"
    id = Column(Integer(20), index = True)
    username = Column(String(50), nullable = False, Index = True)
    email = Column(String(50), nullable = False, Index = True)
    password = Column(String(255), nullable = False)
    locked_until = Optional[DateTime]



