# (No problem statement in the source file)
# Ex 7 - Q2: Inheritance (Vehicle -> Car, Bike)

class Vehicle:
    def Getdetails(self):
        self.make = input("Enter Make: ")
        self.year = input("Enter Year: ")
        self.colour = input("Enter Colour: ")

    def display_info(self):
        print(f"Make: {self.make}, Year: {self.year}, Colour: {self.colour}")

class Car(Vehicle):
    def GetCarDetails(self):
        self.Getdetails()
        self.model = input("Enter Model: ")
        self.capacity = input("Enter Capacity: ")

    def Display_car(self):
        self.display_info()
        print(f"Model: {self.model}, Capacity: {self.capacity}")

class Bike(Vehicle):
    def GetBikeDetails(self):
        self.Getdetails()
        self.type = input("Enter Type: ")
        self.mileage = input("Enter Mileage: ")

    def Display_bike(self):
        self.display_info()
        print(f"Type: {self.type}, Mileage: {self.mileage}")

c = Car()
c.GetCarDetails()
c.Display_car()
