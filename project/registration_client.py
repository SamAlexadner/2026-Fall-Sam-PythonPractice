import sqlite3
import pickle
import datetime

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

DATABASE_NAME = 'registration.db'
STUDENTS_FILE = 'data/students.dat'
COURSES_FILE = 'data/courses.dat'


def main():
    # Create the RegistrationDatabase and DataLoader objects
    # Load courses and students data from files to the tables
    # Create a menu loop to allow the user various kinds of operation until exits.
    db = RegistrationDatabase(DATABASE_NAME)
    loader = DataLoader(db)

    print("Loading initial data...")
    try:
        load_students(loader, db)
        load_courses(loader, db)
    except Exception as err:
        print(f"An error occurred while loading data: {err}")
        db.rollback()
    while True:
        display_menu()
        choice = read_int("Enter your choice: ")

        if choice == 1:
            enroll_student(db)
        elif choice == 2:
            view_all_students(db)
        elif choice == 3:
            view_all_courses(db)
        elif choice == 4:
            view_all_enrollments(db)
        elif choice == 5:
            view_students_in_course(db)
        elif choice == 6:
            view_courses_for_student(db)
        elif choice == 7:
            print("Exiting...")
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
    db.close()

def display_menu():
    # Print the numbered menu of available actions.
    print("\n----- College Registration System -----")
    print("1. Enroll a Student in a Course")
    print("2. View All Students")
    print("3. View All Courses")
    print("4. View All Enrollments")
    print("5. View Students in a Course")
    print("6. View Courses for a Student")
    print("7. Exit")
    print("")
    pass


def read_int(prompt):
    # A utility function shared by all worker function for interger reading and validation.
    # Prompt the user for input and return it as an int, or None if invalid.
    try:
        value = int(input(prompt))
        return value
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return None


def load_students(loader, db):
    # Load STUDENTS_FILE through loader. Print how many records were added
    # and updated. Use try/except statement to catch various error and roll back transaction in error.
    try:
        inserted, updated = loader.load_students(STUDENTS_FILE)
        print(f"Students loaded: {inserted} inserted, {updated} updated.")
    except FileNotFoundError:
        print(f"File {STUDENTS_FILE} not found.")
    except Exception as err:
        print(f"An error occurred: {err}")
        db.rollback()


def load_courses(loader, db):
    # Similar to load_students(loader, db)
    try:
        inserted, updated = loader.load_courses(COURSES_FILE)
        print(f"Courses loaded: {inserted} inserted, {updated} updated.")
    except FileNotFoundError:
        print(f"File {COURSES_FILE} not found.")
    except Exception as err:
        print(f"An error occurred: {err}")
        db.rollback()


def enroll_student(db):
    # Show the current students and courses.
    # Read a StudentID and CourseID from the user and verify both exist.
    # Add the enrollment and print status message of transaction.
    view_all_students(db)
    view_all_courses(db)

    print("\n--- Enroll a Student ---")
    student_id = read_int("Enter Student ID: ")
    if student_id is None:
        return
    course_id = read_int("Enter Course ID: ")
    if course_id is None:
        return
    if not db.student_exists(student_id):
        print("Student not found.")
        return
    if not db.course_exists(course_id):
        print("Course not found.")
        return
    
    enroll_date = input("Enter Enrollment Date (YYYY-MM-DD): ").strip()
    try:
        datetime.date.fromisoformat(enroll_date)
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return    
    
    enrollment = Enrollment(None, student_id, course_id, enroll_date)
    if db.add_enrollment(enrollment):
        print("Student enrolled successfully.")

def view_all_students(db):
    # Print every student in the database.
    students = db.get_all_students()
    print("--- Students ---")
    for student in students:
        print(f"ID: {student.get_student_id()}, Name: {student.get_name()}, Major: {student.get_major()}")
    print("-" * 20)    
    pass


def view_all_courses(db):
    # Print every course in the database.
    courses = db.get_all_courses()
    print("--- Courses ---")
    for course in courses:
        print(f"ID: {course.get_course_id()}, Title: {course.get_title()}, Department: {course.get_department()}, Credits: {course.get_credits()}")
    print("-" * 20)

def view_all_enrollments(db):
    # Print every enrollment as "Student: ...   Course: ...".
    enrollments = db.get_all_enrollments()
    print("--- Enrollments ---")
    if not enrollments:
        print("No enrollments found.")
    else:
        for student_name, course_title in enrollments:
            print(f"Student: {student_name}   Course: {course_title}")
    print("-" * 20)

def view_students_in_course(db):
    # Show the courses
    # Read a CourseID from the user
    # Print every student enrolled in that course.
    view_all_courses(db)
    course_id = read_int("Enter Course ID: ")
    if course_id is None:
        return
    
    # use db, get two things: (class name, [list of students])
    title, student_names = db.get_students_in_course(course_id)
    if title is None:
        print("Course not found.")
    else:
        print(f"--- Students in Course {course_id}: {title} ---")
        if not student_names:
            print("No students enrolled in this course.")
        else:
            for name in student_names:
                print(f"Name: {name}")

def view_courses_for_student(db):
    # Show the students
    # Read a StudentID from the user
    # Print every course that the student is enrolled in.
    view_all_students(db)
    student_id = read_int("Enter Student ID: ")
    if student_id is None:
        return

    student_name, course_titles = db.get_courses_for_student(student_id)
    if student_name is None:
        print("Student not found.")
    else:
        print(f"--- Courses for Student {student_id}: {student_name} ---")
        if not course_titles:
            print("No courses found for this student.")
        else:
            for title in course_titles:
                print(f"Title: {title}")
                
# Execute the main function.
if __name__ == '__main__':
    main()


