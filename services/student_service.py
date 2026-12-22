import json
from models.student import Student

class StudentNotFoundError(Exception):
    pass

class DuplicateStudentError(Exception):
    pass

class StudentService:
    def __init__(self):
        self.__students = []

    def add_student(self, student):
        for existing_student in self.__students:
            if existing_student.student_id == student.student_id:
                raise DuplicateStudentError("Student ID already exists")
        self.__students.append(student)
        print("Student added successfully")

    def view_students(self):
        for student in self.__students:
            student.display()
            print("--------------------")

    def search_student(self, student_id):
        for student in self.__students:
            if student.student_id == student_id:
                student.display()
                return

        raise StudentNotFoundError("Student not found")

    def delete_student(self, student_id):
        for student in self.__students:
            if student.student_id == student_id:
                self.__students.remove(student)
                print("Student deleted successfully")
                return
        raise StudentNotFoundError("Student not found")

    def update_student(self, student_id, email):
        for student in self.__students:
            if student.student_id == student_id:
                student.set_email(email)
                return
        print("Student not found")

    def save_students(self):
        data = []

        for student in self.__students:
            data.append(student.to_dict())

        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)
            
    def load_students(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)

            self.__students = []
            for item in data:
                student = Student(
                    item["student_id"],
                    item["name"],
                    item["email"]
                )
                self.__students.append(student)

        except FileNotFoundError:
            print("No saved students found")