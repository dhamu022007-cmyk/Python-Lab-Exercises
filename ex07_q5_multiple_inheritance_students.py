# (No problem statement in the source file)
# Ex 7 - Q5: Multiple inheritance (Literary and Sports student)

class Student:
    def Total_marks(self):
        self.name = input("Enter Name: ")
        self.roll = input("Enter Roll: ")
        self.testMark = int(input("Enter test mark: "))

    def display(self):
        print(f"\nName: {self.name}\nRoll: {self.roll}\nTest Mark: {self.testMark}")

class Literary_Student(Student):
    def total_marks(self):
        super().Total_marks()
        self.literary_marks = int(input("Enter Literary Marks: "))

    def display(self):
        super().display()
        print(f"Literary Marks: {self.literary_marks}")

class Sports_Student(Student):
    def total_marks(self):
        self.sports_marks = int(input("Enter Sports Marks: "))

    def display(self):
        print(f"Sports Marks: {self.sports_marks}")

class Lit_Sport_Student(Literary_Student, Sports_Student):
    def total_marks(self):
        super().total_marks()
        Sports_Student.total_marks(self)

    def display(self):
        super().display()
        Sports_Student.display(self)
        total = self.testMark + self.literary_marks + self.sports_marks
        print(f"Grand Total: {total}")

obj = Lit_Sport_Student()
obj.total_marks()
obj.display()
