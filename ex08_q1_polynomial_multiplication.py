# (No problem statement in the source file)
# Ex 8 - Q1: Operator overloading - polynomial multiplication

class Polynomial:
    def __init__(self, coeffs):
        self.coeffs = coeffs

    def __mul__(self, other):
        result = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i in range(len(self.coeffs)):
            for j in range(len(other.coeffs)):
                result[i + j] += self.coeffs[i] * other.coeffs[j]
        return Polynomial(result)

    def __str__(self):
        return str(self.coeffs)

c1 = [int(x) for x in input("Enter numbers for polynomial 1: ").split()]
c2 = [int(x) for x in input("Enter numbers for polynomial 2: ").split()]

p1 = Polynomial(c1)
p2 = Polynomial(c2)

print(p1 * p2)
