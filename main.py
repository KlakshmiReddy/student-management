from models.student import Student
from services.student_service import StudentService, StudentNotFoundError, DuplicateStudentError


service = StudentService()
service.load_students()


# student1.set_email("tarun123gmail.com")
# print("Updated Email:", student1.get_email())
# service.search_student(2)
# service.search_student(99)
# service.delete_student(99)
# service.update_student(1, "ravi123.com")
# service.view_students()
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        try:
            student_id = int(input("Enter student ID: "))
            name = input("Enter student name: ")
            email = input("Enter student email: ")
            student = Student(student_id, name, email)
            service.add_student(student)
        except DuplicateStudentError as e:
            print(e)
        except ValueError:
            print("Please enter a valid student ID")
    elif choice == "2":
        service.view_students()
    elif choice == "3":
        try:
            service.search_student(99)
        except StudentNotFoundError as e:
            print(e)
    elif choice == "4":
        service.update_student(2, "ramu@123.com")
    elif choice == "5":
        try:
            service.delete_student(2)
        except StudentNotFoundError as e:
            print(e)
    elif choice == "6":
        service.save_students()
        print("Students saved successfully")
        print("Exiting program...")
        break