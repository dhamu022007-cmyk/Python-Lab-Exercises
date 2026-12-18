# 4. Write a program to repeat the letter the given number.
# Example: g4u2 should give “gggguu” as output

n=input("Enter a string")
opt=''
for x in n:
    if x.isalpha():
        opt+=x
        prev=x
    else:
        opt=opt+prev*(int(x)-1)
print(opt)
