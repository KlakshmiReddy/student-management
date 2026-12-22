from pydantic import BaseModel


class StudentCreate(BaseModel):
    student_id: int
    name: str
    email: str


class StudentUpdate(BaseModel):
    name: str
    email: str