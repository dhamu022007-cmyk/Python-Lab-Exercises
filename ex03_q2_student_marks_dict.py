# 2. Write a program to input student names and marks and create its dictionary and print
# student marks by inputting student names.

students={}
n=int(input("Enter the no.of.students: "))
for i in range(n):
    name=input("Enter student name: ")
    marks=float(input("Enter student marks: "))
    students[name]=marks
search=input("Enter Student name to find marks: ")
if search in students:
    print("Marks: ",students[search])
else:
    print("Student not found")
