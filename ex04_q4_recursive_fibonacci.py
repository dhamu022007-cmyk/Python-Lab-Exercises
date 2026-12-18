# 04.Write a recursive Python function to generate the nth
# Fibonacci number

def fibonacci(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-2)+fibonacci(n-1)


n=int(input("Enter a no.of.terms : "))
for i in range(n):
    print(fibonacci(i),end=" ")
