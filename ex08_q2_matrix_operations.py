# (No problem statement in the source file)
# Ex 8 - Q2: Operator overloading - matrix add, subtract, multiply

class Matrix:
    def __init__(self, data):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

    def __add__(self, other):
        res = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            res.append(row)
        return Matrix(res)

    def __sub__(self, other):
        res = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] - other.data[i][j])
            res.append(row)
        return Matrix(res)

    def __mul__(self, other):
        res = []
        for i in range(self.rows):
            row = []
            for j in range(other.cols):
                total = 0
                for k in range(self.cols):
                    total += self.data[i][k] * other.data[k][j]
                row.append(total)
            res.append(row)
        return Matrix(res)

    def __str__(self):
        return str(self.data)

rows = int(input("Enter number of rows: "))

print("Enter Matrix 1 row by row:")
d1 = []
for i in range(rows):
    d1.append([int(x) for x in input().split()])

print("Enter Matrix 2 row by row:")
d2 = []
for i in range(rows):
    d2.append([int(x) for x in input().split()])

m1 = Matrix(d1)
m2 = Matrix(d2)

print(m1 + m2)
print(m1 - m2)
print(m1 * m2)
