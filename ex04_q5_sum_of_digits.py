# 05.Write a recursive function to find the sum of digits of a
# number.

def sum_of_digits(n):
    if n<10:
        return n
    else:
        return (n%10)+sum_of_digits(n//10)
num=int(input("Enter a number: "))
res=sum_of_digits(num)
print(res)
