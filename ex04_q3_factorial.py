# 03.Factorial of a number from 1 to n

def fact(n):
    result=1
    if n<0:
        print("Factorial is not defined")
    elif n==1:
        return 1
    else:
        for i in range(1,n+1):
            result*=i
        return result
num=int(input("Enter a positive number: "))
res=fact(num)
print("Factorial of {} is : {} ".format(num,res))
