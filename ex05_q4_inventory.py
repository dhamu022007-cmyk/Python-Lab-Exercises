# 04.Inventory

class INVENTORY:
    def __init__(self,m):
        self.id,self.name,self.quantity,self.price=m
    def display(self):
        print("ID OF PRODUCT  :",self.id)
        print("NAME OF PRODUCT :",self.name)
        print("QUANTITY OF PRODUCT :",self.quantity)
        print("PRICE OF PRODUCT  :",self.price)
    def search(self,id):
        if id==self.id:
            print("PRODUCT  IS FOUND".format(id))
            print("ID OF PRODUCT  :", self.id)
            print("NAME OF PRODUCT  :", self.name)
            print("QUANTITY OF PRODUCT :", self.quantity)
            print("PRICE OF PRODUCT  :", self.price)
            flag=1
            return flag
        flag=0
        return flag
n=int(input("Enter the no.of products : "))
m=[]
l=[]
for i in range(n):
    I=int(input("ENTER THE ID of product {} : ".format(i+1)))
    N=input("ENTER THE NAME of product {} : ".format(i+1))
    q=int(input("ENTER THE quantity of product {} : ".format(i+1)))
    p=int(input("ENTER THE price of product {} : ".format(i+1)))
    t=(I,N,q,p)
    m.append(t)
for t in m:
    c=INVENTORY(t)
    l.append(c)
for c in l:
    c.display()
id=int(input("ENTER THE ID of the product to search : "))
flag=0
for c in l:
    if c.search(id):
        flag=1
        break
if flag==0:
    print("PRODUCT NOT FOUND")
max_prod=l[0]
low_stock_list=[]
for c in l:
    if c.price>max_prod.price:
        max_prod=c
    if c.quantity < 20:
        low_stock_list.append(c)
print(f"Most Expensive Product: {max_prod.name} of price {max_prod.price}")


print("\nPRODUCTS WITH LOW STOCK (< 20):")
if low_stock_list:
    for p in low_stock_list:
        print(f"{p.name}: {p.quantity} units left (ID: {p.id})")
else:
    print("No products are low on stock.")
