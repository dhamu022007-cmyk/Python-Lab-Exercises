# 02.Simple calculator

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def mod(a,b):
    return a%b
def pow(a,b):
    return a**b
def sqrt(a):
    return a**(1/2)


print("1.ADDITION\n2.SUBRACTION\n3.MULTIPLICATION\n4.DIVISION\n5.MODULO\n6.POWER\n7.SQUARE\n8.EXIT")
while True:
    c = int(input("Enter a your choice: "))
    if c==1:
        x=int(input("Enter a First number: "))
        y=int(input("Enter a Second number: "))
        z=add(x,y)
        print("The result is ",z)
    elif c==2:
        x=int(input("Enter a First number: "))
        y=int(input("Enter a Second number: "))
        z=sub(x,y)
        print("The result is ",z)
    elif c==3:
        x=int(input("Enter a First number: "))
        y=int(input("Enter a Second number: "))
        z=mul(x,y)
        print("The result is ",z)
    elif c==4:
        x=int(input("Enter a First number: "))
        y=int(input("Enter a Second number: "))
        z=div(x,y)
        print("The result is ",z)
    elif c==5:
        x=int(input("Enter a First number: "))
        y=int(input("Enter a Second number: "))
        z=mod(x,y)
        print("The result is ",z)
    elif c==6:
        x=int(input("Enter a base number: "))
        y=int(input("Enter a power number: "))
        z=pow(x,y)
        print("The result is ",z)
    elif c==7:
        x=int(input("Enter a  number: "))
        z=sqrt(x)
        print("The result is ",z)
    elif c==8:
        print("EXIT")
        break
