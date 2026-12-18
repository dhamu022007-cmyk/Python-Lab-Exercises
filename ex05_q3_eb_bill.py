# 03.EB Bill

class EB:
    def __init__(self,units):
        self.units = units
    def display(self):
        if self.units <=100:
            c=0
            print("BILL: ",c)
        elif self.units>100 and self.units <=200:
            c=(self.units-100)*1.5
            print("BILL: ",c)
        elif self.units>200 and self.units <=300:
            c=(self.units-200)*2.5+150
            print("BILL: ",c)
        elif self.units>300 and self.units <=400:
            c=(self.units-300)*4+150+250
            print("BILL: ",c)
        elif self.units>400:
            c=(self.units-400)*5+400+250+150
            print("BILL: ",c)
        else:
            print("INVALID UNITS")
n=int(input("ENTER THE UNITS: "))
U=EB(n)
U.display()
