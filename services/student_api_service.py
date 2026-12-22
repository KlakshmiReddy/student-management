from sqlalchemy.orm import Session
from models.student_model import StudentModel

class StudentAPIService:

    def __init__(self):
        self.file_name = "students.json"

    def get_students(self, db: Session):
        return db.query(StudentModel).all()

    def add_student(self, db: Session, student):
        existing_student = db.get(
            StudentModel, student["student_id"]
        )

        if existing_student:
            return None

        new_student = StudentModel(**student)

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student
    
    def update_student(self, db: Session, student_id, updated_data):
        student = db.get(StudentModel, student_id)

        if student is None:
            return None

        student.name = updated_data["name"]
        student.email = updated_data["email"]

        db.commit()
        db.refresh(student)

        return student

    def delete_student(self, db: Session, student_id):
        student = db.get(StudentModel, student_id)

        if student is None:
            return False

        db.delete(student)
        db.commit()

        return True
