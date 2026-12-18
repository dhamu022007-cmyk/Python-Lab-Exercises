# 3. Write a Python program to print the following Reverse Semi-Pyramid pattern.
#
# 1
# 2 1
# 3 2 1
# 4 3 2 1
# 5 4 3 2 1

rows = int(input("Enter the number of rows: "))
if rows <= 0:
    print("Please enter a positive integer.")
else:
    for i in range(1, rows + 1):
        for j in range(i,0,-1):
            print(j, end=" ")
        print()
