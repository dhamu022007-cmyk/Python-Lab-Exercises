# 4. Implement a menu-driven Python program to do the following operations in the given list:
#
# o Find the minimum value
# o Add element at the last
# o Print the id of all the elements of the list
# o Print the id of all the elements of the list
# o Slice

list=[10,20,30,40,50]
while True:
    print("\n 1.Find Minimum")
    print("\n 2.Add Elements")
    print("\n 3. Print ID of Elements")
    print("\n 4.Slice List")
    print("\n 5.Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        print("Minimum Value",min(list))
    elif choice==2:
        X=int(input("Enter elements: "))
        list.append(X)
        print("Updated List",list)
    elif choice==3:
        for i in list:
            print(i,"ID: ",id(i))
    elif choice==4:
        print("Sliced List",list[1:3])
    elif choice==5:
        break
