# 2. Write a Python program that Reads the employee’s monthly salary, Reads the
# number of days the employee was absent. Calculates the deduction, if any and
# Displays the final salary after deduction.

S=int(input("Enter the monthly salary: "))
L=int(input("Enter the no.of days of leave taken: "))
if L>2:
   print("Salary after deduction : ",S-((L-2)*500))
else:
   print("Salary: ",S)
