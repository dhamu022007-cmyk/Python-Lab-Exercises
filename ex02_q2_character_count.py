# 2. Write a python program to find number of occurrences of each character

s=input("Enter the string")
checked=""
for ch in s:
    if ch not in checked:
        count=0
        for c in s:
            if ch==c:
                count+=1
        print(ch,"occurs",count,"times")
        checked+=ch
