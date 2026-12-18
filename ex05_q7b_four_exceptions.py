# 07.Four Exception

class Exception:
    def division(self):
        try:
            a=int(input("Enter numertor: "))
            b=int(input("Enter Denominator: "))
            c=a/b
            print("RESULT",c)
        except ZeroDivisionError:
            print("Error: Cannot Divide by Zero ")
        except ValueError:
            print("Error: Enter Valid Integer ")
    def my_list(self):
        try:
            my_list=[1,2,3,4]
            print(my_list)
            i=int(input("Enter the index to search: "))
            print("The element present in the index {} is {} ".format(i,my_list[i]))
        except IndexError:
            print("Error: Index Out of Range")
    def dict(self):
        try:
            d={"name":"Dhamu","age":19,"course":"CSE"}
            print(d)
            k=input("Enter the key to search: ")
            print("Value: ",d[k])
        except KeyError:
            print("Error: Key Not found in Dictionary")
e=Exception()
e.division()
e.my_list()
e.dict()
