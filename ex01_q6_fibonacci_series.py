# 6. Write a Python program to generate the Fibonacci series.

n=int(input("Enter the limit: "))
T1=0
T2=1
print(T1,T2,end="")
for i in range(2,n):
    temp=T1+T2
    T1=T2
    T2=temp
    print(T2,end=" ")
