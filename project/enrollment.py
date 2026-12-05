class Enrollment:
    def __init__(self, enrollment_id,student_id, course_id,enrollment_date):
        self._student_id = student_id
        self._course_id = course_id
        self._enrollment_date = enrollment_date
        self._enrollment_id = enrollment_id

    def get_enrollment_id(self):
        return self._enrollment_id

    def get_student_id(self):
        return self._student_id
    
    def get_course_id(self):
        return self._course_id

    def get_enrollment_date(self):
        return self._enrollment_date

    def set_enrollment_id(self, enrollment_id):
        self._enrollment_id = enrollment_id

    def set_student_id(self, student_id):
        self._student_id = student_id

    def set_course_id(self, course_id):
        self._course_id = course_id
        
    def set_enrollment_date(self, enrollment_date):
        self._enrollment_date = enrollment_date

    def __str__(self):
        return f"Enrollment(enrollment_id={self._enrollment_id}, student_id={self._student_id}, course_id={self._course_id}, enrollment_date={self._enrollment_date})"