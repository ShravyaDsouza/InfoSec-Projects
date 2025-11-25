from sympy import isprime
import random

def check_duplicates(l):
    return len(l) != len(set(l))

def find_primroot(n):
    for i in range(2, n):
        l = [pow(i, j, n) for j in range(n - 1)]
        if not check_duplicates(l):
            return i
    return None

def dh():
    n = int(input("Enter a prime number: "))

    while not isprime(n):
        print("Value of n is not prime. Re-enter the value of n.")
        n = int(input("Enter a prime number: "))

    g = find_primroot(n)
    if g is None:
        print("No primitive root found.")
        return

    print(f"Primitive root: {g}")

    Xa = random.randint(1, n - 1)
    Ya = pow(g, Xa, n)

    Xb = random.randint(1, n - 1)
    Yb = pow(g, Xb, n)

    ka = pow(Yb, Xa, n)
    kb = pow(Ya, Xb, n)

    print(f"Xa: {Xa}, Ya: {Ya}")
    print(f"Xb: {Xb}, Yb: {Yb}")
    print(f"Shared secret key calculated by User A: {ka}")
    print(f"Shared secret key calculated by User B: {kb}")

def main():
    print("/---------------- Diffie-Hellman Algorithm ----------------/\n")
    dh()

if __name__ == "__main__":
    main()
