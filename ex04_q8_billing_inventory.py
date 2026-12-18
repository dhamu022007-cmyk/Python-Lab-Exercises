# 08.Inventory

def sub_total(a , b):
    return int(a)*int(b)
def tot(a):
    if a > 3000:
        print("THE DISCOUNT AMOUNT IS: ",a*0.1)
        a = a - a * 0.1
    return a
def gst(a):
    print("The GST IS:",a*0.05)
    g=a+(a*0.05)
    return g

l=[]
n=int(input("Enter the no.of items: "))
for i in range(n):
    t=tuple(input("Enter name,Quantity,price of item {}: ".format(i+1)).split())
    l.append(t)
total=0
for t in l:
    s=sub_total(t[1],t[2])#function call
    print("Cost of {} is {}".format(t[0],s))
    total+=s
print("Total amount of items is {}".format(total))
discount=tot(total)#function call
print("The total amount after discount is {}".format(discount))
GST=gst(discount)
print("The total aomunt after applying GST is {}".format(GST))
print("")
