import pickle

from student import Student
from course import Course


class DataLoader:
    """Reads student and course data from pickled .dat files and loads data into
    the database. Existing rows should be updated and new rows inserted.
    Each file load is committed as a single transaction.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        # Unpickle the list of (StudentID, Name, Major) tuples from file_path.
        # Commit once when file is successfully loaded.
        # Return (inserted_count, updated_count).

        # read the pickled data from the file
        with open(file_path, 'rb') as infile:
            students_data = pickle.load(infile)
       
        # Initialize counters for inserted and updated students
        inserted_count = 0
        updated_count = 0

        # Process each row of student data
        for row in students_data:
            # row format: (StudentID, Name, Major)
            student = Student(row[0], row[1], row[2])

            # if student exists, update; otherwise, add
            if self.__db.student_exists(student.get_student_id()):
                self.__db.update_student(student)
                updated_count += 1
            else:
                self.__db.add_student(student)
                inserted_count += 1
        
        # after loading the file have been committed
        self.__db.commit()
        return (inserted_count, updated_count)


    def load_courses(self, file_path):
        # Unpickle the list of (CourseID, Title, Department, Credits) tuples
        # from file_path. Commit once after the entire file has been processed. 
        # Return(inserted_count, updated_count).

        # read the pickled data from the file
        with open(file_path, 'rb') as infile:
            courses_data = pickle.load(infile)

        # Initialize counters for inserted and updated courses
        inserted_count = 0
        updated_count = 0

        # Process each row of course data
        for row in courses_data:
            # row format: (CourseID, Title, Department, Credits)
            course = Course(row[0], row[1], row[2], row[3])

            # if course exists, update; otherwise, add
            if self.__db.course_exists(course.get_course_id()):
                self.__db.update_course(course)
                updated_count += 1
            else:
                self.__db.add_course(course)
                inserted_count += 1

        # after loading the file have been committed
        self.__db.commit()

        return (inserted_count, updated_count)
    


    def load_students(self, file_path):
        with open(file_path, 'rb') as infile:
            students_data = pickle.load(infile)

        inserted_count = 0
        updated_count = 0

        for row in students_data:
            student = Student(row[0], row[1], row[2])
            if self.__db.student_exists(student.get_student_id()):
                self.__db.update_student(student)
                updated_count += 1
            else:
                self.__db.add_student(student)
                inserted_count += 1

        self.__db.commit()
        return (inserted_count, updated_count)

    def load_courses(self, file_path):
        with open(file_path, 'rb') as infile:
            courses_data = pickle.load(infile)

        inserted_count = 0
        updated_count = 0

        for row in courses_data:
            course = Course(row[0], row[1], row[2], row[3])
            if self.__db.course_exists(course.get_course_id()):
                self.__db.update_course(course)
                updated_count += 1
            else:
                self.__db.add_course(course)
                inserted_count += 1

        self.__db.commit()
        return (inserted_count, updated_count)

    