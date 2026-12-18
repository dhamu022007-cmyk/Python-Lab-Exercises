# 1. Implement a Python program to create an outer class named ‘University’ with inner class
# ‘Students’.
# Class University
# Variables- university_name, student ( empty list of objects)
# Methods- add_student, remove_student, display_all
# Class Student
# Variables – rollno, name, university
# Methods – display details
#
# i. Observe the number of references of student and university with reference counting
# behaviour
# ii. Implement the garbage collection to monitor and handle the student objects when
# they go out scope or are no longer needed to free memory space.

import sys
import gc

class University:
    def __init__(self, university_name):
        self.university_name = university_name
        self.student_list = []

    def add_student(self, rollno, name):
        new_student = self.Student(rollno, name, self)
        self.student_list.append(new_student)
        print("Success: Student added.")
        print("Student Reference Count:", sys.getrefcount(new_student) - 1)

    def remove_student(self, rollno):
        for s in self.student_list:
            if str(s.rollno) == str(rollno):
                self.student_list.remove(s)
                print("Success: Student removed.")
                gc.collect()
                return
        print("Error: Roll number not found.")

    def display_all(self):
        print("\n--- " + self.university_name + " Records ---")
        if not self.student_list:
            print("No students enrolled.")
        for s in self.student_list:
            s.display_details()
        print("University Reference Count:", sys.getrefcount(self) - 1)

    class Student:
        def __init__(self, rollno, name, university):
            self.rollno = rollno
            self.name = name
            self.university = university

        def display_details(self):
            print("Roll: " + str(self.rollno) + " | Name: " + self.name + " | Uni: " + self.university.university_name)

        def __del__(self):
            print("Garbage Collector: Memory freed for " + self.name)

uni_name = input("Enter University Name: ")
my_uni = University(uni_name)

active = True
while active:
    print("\n1. Add Student\n2. Remove Student\n3. Display All\n4. Exit")
    choice = input("Select an option: ")

    if choice == "1":
        r = input("Enter Roll No: ")
        n = input("Enter Name: ")
        my_uni.add_student(r, n)
    elif choice == "2":
        r = input("Enter Roll No to remove: ")
        my_uni.remove_student(r)
    elif choice == "3":
        my_uni.display_all()
    elif choice == "4":
        active = False
        print("Closing application...")

print("Program ended.")
