# 2. Create an Employee class with an inner class Address to represent an employee and their
# address details.
# i. Implement methods to display employee information, including their address.
# ii. Simulate the hiring and resignation of employees, and implement garbage
# collection to handle the objects when they go out of scope.

import gc
class Employee:
    # Inner class to represent Address
    class Address:
        def __init__(self, city, state):
            self.city = city
            self.state = state
        def __str__(self):
            return f"{self.city}, {self.state}"
    def __init__(self, emp_id, name, city, state):
        self.emp_id = emp_id
        self.name = name
        self.address = self.Address(city, state)
        print(f"\n---Employee {self.name} (ID: {self.emp_id}) has been hired---")
    def display_info(self):
        print("-" * 30)
        print(f"Employee ID : {self.emp_id}")
        print(f"Name        : {self.name}")
        print(f"Address     : {self.address}")
        print("-" * 30)
    def __del__(self):
        print(f"--- [RESIGNATION] Garbage Collector: Memory for {self.name} has been cleared. ---")
def main():
    eid = input("Enter Employee ID: ")
    ename = input("Enter Employee Name: ")
    ecity = input("Enter City: ")
    estate = input("Enter State: ")
    emp = Employee(eid, ename, ecity, estate)
    emp.display_info()
    del emp
    gc.collect()
if __name__ == "__main__":
    main()
