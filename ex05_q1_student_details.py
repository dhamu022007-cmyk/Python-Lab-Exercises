# 01.Student details

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def display(self):
        print("STUDENT NAME:",self.name)
        print("Roll:",self.roll)
        print("MARKS:",self.marks)
        tot=sum(self.marks)
        avg=tot/5
        print("TOTAL:", tot)
        print("AVERAGE:", avg)
        if avg>=90:
            g="O"
            print("Grade:",g)
        elif avg>80 and avg<90:
            g="A+"
            print("Grade:",g)
        elif avg>70 and avg<80:
            g="A"
            print("Grade:",g)
        elif avg>60 and avg<70:
            g="B"
        elif avg>50 and avg<60:
            g="C"
            print("Grade:",g)
        else:
            g="RA"
            print("Grade:",g)

m = int(input("Enter the number of students:"))
l=[]
for i in range(m):
    n = input("Enter the student {} name:".format(i + 1))
    roll = int(input("Enter the roll number of student {} :".format(i + 1)))
    marks=[]
    for j in range(5):
        marks.append(int(input("Enter the mark of subject {} for student {} ".format(j+1,i + 1))))
    s=Student(n,roll,marks)
    l.append(s)
for s in l:
    s.display()
