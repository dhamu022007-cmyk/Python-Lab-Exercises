# (No problem statement in the source file)
# Ex 8 - Q3: Operator overloading - 3D vector operations

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, num):
        return Vector(self.x * num, self.y * num, self.z * num)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y and self.z == other.z

    def dot(self, other):
        return (self.x * other.x) + (self.y * other.y) + (self.z * other.z)

    def cross(self, other):
        nx = (self.y * other.z) - (self.z * other.y)
        ny = (self.z * other.x) - (self.x * other.z)
        nz = (self.x * other.y) - (self.y * other.x)
        return Vector(nx, ny, nz)

    def __str__(self):
        return f"[{self.x}, {self.y}, {self.z}]"

vals1 = [int(i) for i in input("Enter x, y, z for Vector 1: ").split()]
vals2 = [int(i) for i in input("Enter x, y, z for Vector 2: ").split()]
num = int(input("Enter a number to multiply: "))

v1 = Vector(vals1[0], vals1[1], vals1[2])
v2 = Vector(vals2[0], vals2[1], vals2[2])

print(v1 + v2)
print(v1 - v2)
print(v1 * num)
print(v1 == v2)
print(v1.dot(v2))
print(v1.cross(v2))
