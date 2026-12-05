import sqlite3

from student import Student
from course import Course


class RegistrationDatabase:
    """Handles all SQLite operations for the College Registration System."""

    def __init__(self, db_name='registration.db'):
        self.__conn = sqlite3.connect(db_name)
        self.__conn.execute('PRAGMA foreign_keys = ON')
        self.__cur = self.__conn.cursor()
        self.__create_tables()

    def __create_tables(self):
        sql_student = '''
        CREATE TABLE IF NOT EXISTS Students(
            StudentID INTEGER PRIMARY KEY,
            Name TEXT NOT NULL,
            Major TEXT
        )'''
        self.__cur.execute(sql_student)

        sql_course = '''
        CREATE TABLE IF NOT EXISTS Courses(
            CourseID INTEGER PRIMARY KEY,
            Title TEXT NOT NULL,
            Department TEXT NOT NULL,
            Credits INTEGER NOT NULL
        )'''
        self.__cur.execute(sql_course)

        sql_enrollment = '''
        CREATE TABLE IF NOT EXISTS Enrollments(
            EnrollmentID INTEGER PRIMARY KEY AUTOINCREMENT,
            StudentID INTEGER,
            CourseID INTEGER,
            EnrollDate TEXT NOT NULL,
            FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
            FOREIGN KEY (CourseID) REFERENCES Courses(CourseID),
            UNIQUE(StudentID, CourseID)
        )
        '''
        self.__cur.execute(sql_enrollment)
        self.__conn.commit()

    # ---------------- Students ----------------

    def add_student(self, student):
        # ready SQL statement
        sql = "INSERT INTO Students (StudentID, Name, Major) VALUES (?, ?, ?)"
        value = (student.get_student_id(), student.get_name(), student.get_major())
        try:
            self.__cur.execute(sql, value)
        except sqlite3.Error as err:
            print(f"Error occurred while adding student: {err}")
            self.__conn.rollback()

    def update_student(self, student):
        # Update the Name and Major columns of the row whose StudentID matches
        # the given Student object.
        sql = "UPDATE Students SET Name = ?, Major = ? WHERE StudentID = ?"
        value = (student.get_name(), student.get_major(), student.get_student_id())
        try:
            self.__cur.execute(sql, value)
        except sqlite3.Error as err:
            print(f"Error occurred while updating student: {err}")
            self.__conn.rollback()

    def student_exists(self, student_id):
        # Return True if a row with this StudentID exists in Students, False otherwise.
        # use SELECT 1 for better performance
        self.__cur.execute("SELECT 1 FROM Students WHERE StudentID = ?", (student_id,))
        # fetchone()only returns the first row of the 
        # result set, or None if no rows are returned
        return self.__cur.fetchone() is not None

    def get_all_students(self):
        # Return a list of Student objects, one per row in Students, ordered by StudentID.
        self.__cur.execute("SELECT StudentID, Name, Major FROM Students ORDER BY StudentID")
        rows = self.__cur.fetchall()
        students = []
        # row is a tuple containing the values for 
        # each column in the result set,but user like list more
        # row[0], row[1], row[2] correspond to StudentID, Name, and Major respectively
        for row in rows:
            student = Student(row[0], row[1], row[2])
            students.append(student)
        return students

    # ---------------- Courses ----------------

    def add_course(self, course):
        # Insert a new row into the Courses table using the given Course object.
        sql = "INSERT INTO Courses (CourseID, Title, Department, Credits) VALUES (?, ?, ?, ?)"
        value = (course.get_course_id(), course.get_title(), course.get_department(), course.get_credits())
        try:
            self.__cur.execute(sql, value)
        except sqlite3.Error as err:
            print(f"Error occurred while adding course: {err}")
            self.__conn.rollback()

    def update_course(self, course):
        # Update the Title, Department, and Credits columns of the row whose
        # CourseID matches the given Course object.
        sql = "UPDATE Courses SET Title = ?, Department = ?, Credits = ? WHERE CourseID = ?"
        value = (course.get_title(), course.get_department(), course.get_credits(), course.get_course_id())
        try:
            self.__cur.execute(sql, value)
        except sqlite3.Error as err:
            print(f"Error occurred while updating course: {err}")
            self.__conn.rollback()

    def course_exists(self, course_id):
        # Return True if a row with this CourseID exists in Courses, False otherwise.
        self.__cur.execute("SELECT 1 FROM Courses WHERE CourseID = ?", (course_id,))
        rows = self.__cur.fetchone() 
        return rows is not None

    def get_all_courses(self):
        # Return a list of Course objects, one per row in Courses, ordered by CourseID.
        self.__cur.execute("SELECT CourseID, Title, Department, Credits FROM Courses ORDER BY CourseID")
        rows = self.__cur.fetchall()
        courses = []
        for row in rows:
            course = Course(row[0], row[1], row[2], row[3])
            courses.append(course)
        return courses

    # ---------------- Enrollments ----------------

    def add_enrollment(self, enrollment):
        # Insert a new row into the Enrollments table using the given Enrollment
        # object, then commit immediately.
        # ready SQL statement
        sql = "INSERT INTO Enrollments (StudentID, CourseID, EnrollDate) VALUES (?, ?, ?)"
        value = (enrollment.get_student_id(), enrollment.get_course_id(), enrollment.get_enrollment_date())
        try:
            self.__cur.execute(sql, value)
            self.__conn.commit()
            return True
        
        except sqlite3.IntegrityError:
            print("Error: Enrollment already exists or invalid StudentID/CourseID.")
            self.__conn.rollback()
            return False
        
        except sqlite3.Error as err:
            print(f"Error occurred while adding enrollment: {err}")
            self.__conn.rollback()
            return False

    def get_all_enrollments(self):
        # Return a list of (student name, course title) tuples, one per row in
        # Enrollments, joined with Students and Courses.
        sql = """
        SELECT Students.Name, Courses.Title
        FROM Enrollments
        JOIN Students ON Enrollments.StudentID = Students.StudentID
        JOIN Courses ON Enrollments.CourseID = Courses.CourseID
        """
        self.__cur.execute(sql)
        rows = self.__cur.fetchall()
        return rows

    def get_students_in_course(self, course_id):
        # Return a (course title, list of student names) tuple for the given
        # CourseID. The title should be None if the course does not exist.
        self.__cur.execute("SELECT Title FROM Courses WHERE CourseID = ?", (course_id,))
        course_title = self.__cur.fetchone()
        if not course_title:
            return (None, [])

        sql = """
            SELECT Students.Name
            FROM Enrollments
            JOIN Students ON Enrollments.StudentID = Students.StudentID
            WHERE Enrollments.CourseID = ?
        """
        self.__cur.execute(sql, (course_id,))
        student_rows = self.__cur.fetchall()
        student_names = [row[0] for row in student_rows]
        return (course_title[0], student_names)

    def get_courses_for_student(self, student_id):
        # Return a (student name, list of course titles) tuple for the given
        # StudentID. The name should be None if the student does not exist.
        self.__cur.execute("SELECT Name FROM Students WHERE StudentID = ?", (student_id,))
        student_name = self.__cur.fetchone()
        if not student_name:
            return (None, []) 

        sql = """
            SELECT Courses.Title
            FROM Enrollments
            JOIN Courses ON Enrollments.CourseID = Courses.CourseID
            WHERE Enrollments.StudentID = ?
        """
        self.__cur.execute(sql, (student_id,))
        course_rows = self.__cur.fetchall()
        course_titles = [row[0] for row in course_rows]
        return (student_name[0], course_titles)

    # ---------------- Transaction control ----------------

    def commit(self):
        # Commit any pending changes to the database.
        self.__conn.commit()

    def rollback(self):
        # Roll back any pending, uncommitted changes to the database.
        self.__conn.rollback()

    def close(self):
        # Close the database connection.
        self.__conn.close()


