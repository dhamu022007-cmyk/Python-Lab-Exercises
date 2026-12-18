# 5. Implement a Python program to create an outer class named ‘Company’ with instance
# variables ‘cname’ and ‘employees’ initialized as an empty list in the constructor.
# Additionally, include an inner class ‘Employee’ with instance variables ‘emp_id’ and
# ‘emp_name’, along with a method ‘display_details() to display the employee’s details,
# including the company name. Use the instance variable ‘cname’ to display the name of the
# company to which the employee belongs in the ‘display_details()’ method. For adding
# employee to the company pass the ‘emp_id’ and ‘emp_name’ as parameters to the
# ‘add_employee()’ method within the ‘Company’ class. Similarly, for removing an employee
# based on their employee id pass the ‘emp_id’ as a parameter to the ‘remove_employee()’
# method. Create the instance of the ‘Company’ class with the company name as a parameter.
# Dynamically read the number of employees (num_employees). Use a ‘for’ loop with ‘range’
# to iterate over the number of employees (num_employees). Within the loop, prompt the
# user to input the ‘emp_id’ and ‘emp_name’ of each employee, and then add them to the
# company using the ‘add_employee()’ method. Display the details of all employees added to
# the company. Similarly, prompt the user to input the ‘emp_id’ of each employee to remove
# them from the company using the ‘remove_employee()’ method. Finally, display the details
# of all the employees after their removal from the company. Additionally, simulate the hiring
# and resignation of employees, observe the number of references of employee and company
#
# with reference counting behaviour, and implement garbage collection to monitor and
# handle the employee objects when they go out of scope or are no longer needed to free
# memory space.

import sys
import gc

class Company:
    def __init__(self, cname):
        self.cname = cname
        self.employees = []

    def add_employee(self, emp_id, emp_name):
        new_employee = self.Employee(emp_id, emp_name, self)
        self.employees.append(new_employee)
        print("Hiring: " + emp_name)
        print("Employee Reference Count:", sys.getrefcount(new_employee) - 1)
        print("Company Reference Count:", sys.getrefcount(self) - 1)

    def remove_employee(self, emp_id):
        for emp in self.employees:
            if str(emp.emp_id) == str(emp_id):
                print("Resignation: " + emp.emp_name)
                self.employees.remove(emp)
                gc.collect()
                return
        print("Employee ID not found.")

    def display_all(self):
        print("\n--- " + self.cname + " Current Employees ---")
        if not self.employees:
            print("No employees found.")
        for emp in self.employees:
            emp.display_details()

    class Employee:
        def __init__(self, emp_id, emp_name, company_obj):
            self.emp_id = emp_id
            self.emp_name = emp_name
            self.company = company_obj

        def display_details(self):
            print("ID: " + str(self.emp_id) + " | Name: " + self.emp_name + " | Company: " + self.company.cname)

        def __del__(self):
            print("Garbage Collector: Freeing memory for " + self.emp_name)

name = input("Enter Company Name: ")
my_company = Company(name)

num_employees = int(input("Enter number of employees to hire: "))
for i in range(num_employees):
    id_input = input("Enter Employee ID: ")
    name_input = input("Enter Employee Name: ")
    my_company.add_employee(id_input, name_input)

my_company.display_all()

num_to_remove = int(input("\nEnter number of employees to remove: "))
for i in range(num_to_remove):
    rid = input("Enter Employee ID to remove: ")
    my_company.remove_employee(rid)

print("\nPost-Resignation List:")
my_company.display_all()
