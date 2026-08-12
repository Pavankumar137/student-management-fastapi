from sqlalchemy import Column,String,Integer
from database import Base

class Student(Base):
    __tablename__ = "student_info"
    id = Column(Integer,primary_key=True)
    course = Column(String)
    location = Column(String)

    