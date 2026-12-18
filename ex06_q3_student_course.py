# 3. Design a system where Student is an outer class and Course is an inner class representing
# the courses taken by a student.
# i. Implement methods to display student details along with their enrolled courses.
# ii. Simulate student registrations and observe the reference counting behavior.

import sys
import gc

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.courses = []

    def register_course(self, course_name):
        new_course = self.Course(course_name)
        self.courses.append(new_course)
        print("Enrolled in: " + course_name)
        print("Course Reference Count: " + str(sys.getrefcount(new_course) - 1))

    def display_details(self):
        print("\nStudent: " + self.name + " (ID: " + str(self.student_id) + ")")
        print("Enrolled Courses:")
        if not self.courses:
            print("- None")
        for c in self.courses:
            c.display_info()
        print("Student Reference Count: " + str(sys.getrefcount(self) - 1))

    class Course:
        def __init__(self, course_name):
            self.course_name = course_name

        def display_info(self):
            print("- " + self.course_name)

        def __del__(self):
            print("Garbage Collector: Course " + self.course_name + " object destroyed")

s_name = input("Enter Student Name: ")
s_id = input("Enter Student ID: ")
obj_student = Student(s_name, s_id)

count = int(input("How many courses to register? "))
for i in range(count):
    cn = input("Enter Course Name: ")
    obj_student.register_course(cn)

obj_student.display_details()

print("\nClearing all registrations...")
obj_student.courses.clear()
gc.collect()

print("\nFinal State:")
obj_student.display_details()
