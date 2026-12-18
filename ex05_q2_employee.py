# 02.Employee

class Employee:
    def __init__(self,name,id,basic):
        self.name = name
        self.id = id
        self.basic = basic
    def display(self):
        print("EMPLOYEE NAME: ",self.name)
        print("EMPLOYEE ID: ",self.id)
        print("BASIC PAY",self.basic)
        da=0.1*self.basic
        hra=0.2*self.basic
        gross=self.basic+da+hra
        print("DAILY ALLOWANCE: ",da)
        print("HOUSE RENT ALLOWANCE: ",hra)
        print("GROSS PAY: ",gross)
m=int(input("Enter the no.of Employees:"))
l=[]
for i in range(m):
   n=input("Enter the name of the employee {}: ".format(i+1))
   I=int(input("Enter the id of the employee {}: ".format(i+1)))
   b=int(input("Enter the basic pay of the employee {}: ".format(i+1)))
   e=Employee(n,I,b)
   l.append(e)
for e in l:
    e.display()
