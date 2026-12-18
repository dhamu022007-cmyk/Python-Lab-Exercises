# (No problem statement in the source file)
# Ex 7 - Q1: Multilevel inheritance (Department -> Course -> Student)

class Department:
    def getdeptdetails(self):
        self.dept_id = input("Enter Dept ID: ")
        self.dept_name = input("Enter Dept Name: ")

    def printdept(self):
        print(f"Dept ID: {self.dept_id}\nDept Name: {self.dept_name}")

class Course(Department):
    def getcourse(self):
        self.code = input("Enter Course Code: ")
        self.cname = input("Enter Course Name: ")
        self.duration = input("Enter Duration: ")

    def printcourse(self):
        print(f"Course: {self.cname} ({self.code})\nDuration: {self.duration}")

class Student(Course):
    def getdetails(self):
        self.getdeptdetails()
        self.getcourse()
        self.rollno = input("Enter Roll No: ")
        self.sname = input("Enter Student Name: ")
        self.mark = input("Enter Marks: ")

    def printstudent(self):
        self.printdept()
        self.printcourse()
        print(f"Roll No: {self.rollno}\nName: {self.sname}\nMarks: {self.mark}")

s = Student()
s.getdetails()
s.printstudent()
