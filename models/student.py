from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from base import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_code = Column(String(50), nullable=False, unique=True)
    full_name = Column(String(50), nullable=False)
    email = Column(String(50), nullable=False, unique=True)
    age = Column(Integer, nullable=False)
    gender = Column(String(10), nullable=False)

    class_id = Column(Integer, ForeignKey("classrooms.id"))
    classrooms = relationship("Classroom", back_populates="students")