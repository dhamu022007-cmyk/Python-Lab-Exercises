# 06. To find factors and prime factors of a number using modules
#  Create two python file Functions_module.py and mainpgm.py
#  In function_module.py file create two functions, one to find factors and
# another to find prime factors
#  In mainpgm.py file import first file and execute.

def factors(n):
    factors=[]
    for i in range(1,n+1):
        if n%i==0:
            factors.append(i)
    return factors
def prime_factors(n):
    fact=[]
    for i in range(2,n+1):
        while n%i==0:
            fact.append(i)
            n=n//i
        if n==1:
            break
    return fact
