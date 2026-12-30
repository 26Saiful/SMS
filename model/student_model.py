from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone

from database import engine, Base

class Student(Base):
    __tablename__="Table_Student"
    student_id=Column(Integer,primary_key=True,autoincrement=True)
    name=Column(String(100),nullable=False)
    age=Column(Integer,nullable=False)
    email=Column(String(100))
    roll=Column(String(100),nullable=False,unique=True)
    created_at=Column(DateTime,nullable= False,default=lambda:datetime.now(timezone.utc))
    updated_at=Column(DateTime,nullable=False ,
                      default=lambda :datetime.now(timezone.utc),
                      onupdate=datetime.now(timezone.utc))




