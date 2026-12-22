from sqlalchemy import Column, Integer, String
from config.database import Base


class StudentModel(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False)