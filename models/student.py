class Student:
    def __init__(self, student_id, name, email):
        self.student_id = student_id
        self.name = name
        self.__email = email

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.get_email()
        }

    def get_email(self):
        return self.__email
    def set_email(self, email):
        if "@" not in email:
            print("Invalid email")
            return

        self.__email = email
        print("Email updated successfully")

    def display(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Email:", self.__email)