# 5. Write a Python program to implement a simple Inventory Management System using tuple
# records. Each product in the inventory should be stored as a tuple containing: (Product_ID,
# Product_Name, Quantity, Price).The program should perform the following operations:
# 1. Store multiple product records in a tuple called inventory.
# 2. Display all the product details.
# 3. Allow the user to search for a product using Product ID and display the product
# details if found.
# 4. Find and display the product with the highest price.
# 5. Display all low stock products where the quantity is less than 20.

inventory=(
    (101,"pen",50,10),
    (102,"Book",15,100),
    (103,"Pencil",80,5),101
    (104,"Bag",10,500)
)
print("\n All Products:")
for P in inventory:
    print(P)
pid=int(input("Enter product ID to search :"))
for P in inventory:
    if P[0]==pid:
        print("Product Found:",P)
max_price=max(inventory,key=lambda x:x[3])
print("\nHighest Price Product:",max_price)
print("\nLow stock products (Quantity<20): ")
for P in inventory:
    if P[2]<20:
        print(P)
