# 01.Write a Python program to check whether a number can
# be expressed as Sum of Two Prime Numbers using
# function

def is_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True
def can_be_expressed_as_sum_of_primes(n):
    prime_pairs = []
    for i in range(2, n // 2 + 1):
        if is_prime(i) and is_prime(n - i):
            prime_pairs.append((i, n - i))
    return prime_pairs
def main():
        num = int(input("Enter a positive integer: "))
        if num <= 2:
            print("Number must be greater than 2.")
            return

        pairs = can_be_expressed_as_sum_of_primes(num)
        if pairs:
            print(f"{num} can be expressed as the sum of two prime numbers:")
            for p1, p2 in pairs:
                print(f"{p1} + {p2} = {num}")
        else:
            print(f"{num} cannot be expressed as the sum of two prime numbers.")
if __name__ == "__main__":
    main()
