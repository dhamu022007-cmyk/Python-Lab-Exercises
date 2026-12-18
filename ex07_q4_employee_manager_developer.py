# (No problem statement in the source file)
# Ex 7 - Q4: Inheritance (Employee -> Manager, Developer) with bonus calculation

class Employee:
    def get(self):
        self.id=input("Enter ID: ")
        self.name=input("Enter Name:")
        self.salary=float(input("Enter Salary: "))
        self.percentage=float(input("Enter percentage: "))
    def calculate_bonus(self):
        return (self.salary * self.percentage) / 100

class Manager(Employee):
    def manager_details(self):
        print("------MANAGER------")
        self.get()
        self.Department=input("Enter Department:")
        self.team_size=input("Enter team size:")
        self.allowance=float(input("Enter Allowance:"))
    def printManager(self):
        bonus = self.calculate_bonus() + self.allowance
        print("------MANAGER------")
        print(f"Name: {self.name},ID:{self.id},Salary:{self.salary},Dept: {self.Department},Team Size:{self.team_size}, Total Bonus: {bonus}")

class Developer(Employee):
    def developer_details(self):
        print("------DEVELOPER------")
        self.get()
        self.project=input("Enter Project:")
        self.exp=input("Enter Experience:")

    def printDeveloper(self):
        print("------DEVELOPER------")
        print(f"Name: {self.name},ID:{self.id},Salary:{self.salary}, Project: {self.project}, Bonus: {self.calculate_bonus()}")

m=Manager()
d=Developer()
m.manager_details()
print()
m.printManager()
print()
d.developer_details()
print()
d.printDeveloper()
