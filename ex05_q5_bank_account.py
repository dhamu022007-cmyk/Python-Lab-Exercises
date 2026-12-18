# 05.Bank Account

class InsufficientBalanceError(Exception):
    pass
class InvalidAmountError(Exception):
    pass
class BankAccount:
    def getdetails(self):
        self.name=input("ENTER ACCOUNT HOLDER NAME: ")
        self.accno=input("Enter 8 digit Account number: ")
        self.bal=float(input("Enter Initial Balance: "))
        while True:
            c=int(input("Press 1 for Deposit\nPress 2 for Withdrawal\nPress 3 for Exit\n "))
            if c==1:
                self.deposit()
            elif c==2:
                self.withdrawal()
            elif c==3:
                print("EXIT")
                break
    def deposit(self):
        try:
            d=float(input("Enter the amount to deposit: "))
            if d<=0:
                raise InvalidAmountError("Invalid Deposit Amount")
            self.bal+=d
            print("Deposited Successfully")
            self.display()
        except InvalidAmountError as e:
            print("Error: ",e)
    def withdrawal(self):
        try:
            w=float(input("Enter the amount to withdrawal: "))
            if w<=0:
                raise InvalidAmountError("Invalid Withdrawal Amount")
            if w>self.bal:
                raise InsufficientBalanceError("Inufficient Balance")
            self.bal-=w
            print("Withdrawal Successfully")
            self.display()
        except (InsufficientBalanceError,InvalidAmountError) as k:
            print("Error: ",k)
    def display(self):
        print("-----ACCOUNT DETAILS-----")
        print("NAME: {}\nACCOUNT NUMBER: {}\nBALANCE: {}".format(self.name,self.accno,self.bal))

b=BankAccount()
b.getdetails()
