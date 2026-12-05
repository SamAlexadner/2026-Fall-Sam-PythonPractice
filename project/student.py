class Student:
    def __init__(self, student_id, name, major):
        self.student_id = student_id
        self.name = name
        self.major = major

    def get_student_id(self):
        return self.student_id
    
    def get_name(self):
        return self.name
    
    def get_major(self):
        return self.major
    
    def set_student_id(self, student_id):
        self.student_id = student_id

    def set_name(self, name):
        self.name = name

    def set_major(self, major):
        self.major = major

    def __str__(self):
        return f"Student(ID: {self.student_id}, Name: {self.name}, Major: {self.major})"