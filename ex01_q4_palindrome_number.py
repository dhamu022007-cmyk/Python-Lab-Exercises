# 4. Write a Python program to find the given number is palindrome or not

N=int(input("Enter a Number: "))
i=0
ori=N
while N>0:
    r=N%10
    i=i*10+r
    N=N//10
if(i==ori):
    print("PALINDROME")
else:
    print("NOT PALINDROME")
