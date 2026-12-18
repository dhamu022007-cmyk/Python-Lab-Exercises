# (No problem statement in the source file)
# Ex 9 - Q3: Read a CSV file and calculate salaries

import csv
def calculate_salary(basic_pay):
    hra = basic_pay * 0.10  # 10% House Rent Allowance
    da = basic_pay * 0.05  # 5% Dearness Allowance
    total = basic_pay + hra + da
    return total
file = open("employees.csv", "r")
csv_reader = csv.reader(file)
print("--- Employee Salary Details ---")
for row in csv_reader:
    emp_id = row[0]
    name = row[1]
    basic_pay = float(row[2])  # Convert text to number
    total_salary = calculate_salary(basic_pay)
    print(f"ID: {emp_id} | Name: {name} | Total Salary: ${total_salary:.2f}")

file.close()
