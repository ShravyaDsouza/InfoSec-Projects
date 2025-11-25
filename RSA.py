# Implement RSA asymmetric algorithm in Python
from sympy import *
import math

PU = []
PR = []

def encryption(pt):
    return pow(pt, PU[0]) % PU[1]

def decryption(pt):
    return pow(pt, PR[0]) % PU[1]
def key_generation(p,q):
    n = p*q
    totient = (p-1)*(q-1)
    e = 2
    while e < totient:
        if math.gcd(e, totient) == 1:
            break
        else:
            e += 1

    k = 0
    d = 0
    while k < e:
        if ((1 + k * totient)/e).is_integer():
            d = int((1 + k * totient)/e)
            break
        else:
            k += 1

    PU.append(e)
    PR.append(d)

    PU.append(n)
    PR.append(n)


def main():
    while True:
        p = int(input("Enter the value of p: "))
        q = int(input("Enter the value of q: "))
        if isprime(p) and isprime(q) and p !=q:
            break
        else :
            print("p and q should be two different prime numbers")
            continue

    key_generation(p,q)

    ch = True
    print("----------------------Encryption-----------------------")

    while ch:
        pt = int(input("Enter the plain-text: "))
        if pt < PU[1]:
            print("The Cipher Text is :",encryption(pt))
            break
        else :
            print("The plain text is too big")
        ch = input("Do you wish to continue?(y/n)").lower()
        if ch == 'n':
            break
    print("----------------------Decryption-----------------------")

    while ch:
        ct = int(input("Enter the cypher-text: "))
        print("The Plain Text is :",decryption(ct))
        ch = input("Do you wish to continue?(y/n)").lower()
        if ch == 'n':
            break


if __name__ == '__main__':
    main()