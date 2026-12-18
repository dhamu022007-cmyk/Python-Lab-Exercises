# (No problem statement in the source file)
# Ex 7 - Q3: Inheritance and method overriding (Product -> Electronics, Clothing)

class Product:
    def Getdetails(self):
        self.id=input("Enter ID:")
        self.name=input("Enter Name: ")
        self.price=int(input("Enter Price: "))

    def add_to_cart(self):
        print(f"{self.name} added to cart.")
    def display(self):
        print(f"ID: {self.id}, Name: {self.name}, Price: ₹{self.price}")
class Electronics(Product):
    def GetElectronicsDetails(self):
        print("-- Electronics --")

        self.Getdetails()
        self.brand =input("Enter Brand: ")
        self.warranty = input("Enter warranty")

    def display(self):
        super().display()
        print(f"Brand: {self.brand}, Warranty: {self.warranty} years")
class Clothing(Product):

    def GetClothDetails(self):
        print("-- Clothing --")
        self.Getdetails()
        self.type = input("Enter type:")
        self.size = input("Enter size:")
        self.color=input("Enter color:")

    def display(self):
        super().display()
        print(f"Type: {self.type}, Size: {self.size}, Color: {self.color}")
e1 = Electronics()
c1 = Clothing()
e1.GetElectronicsDetails()
print()
c1.GetClothDetails()
print()
e1.display()
print()
c1.display()
print()
e1.add_to_cart()
c1.add_to_cart()
