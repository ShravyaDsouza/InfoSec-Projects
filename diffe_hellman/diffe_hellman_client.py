import socket
import random
from sympy import isprime

def diffie_hellman_client():
    n = int(input("Enter a prime number:"))
    while not isprime(n):
        print("Value of n is not prime. Re-enter the value of n.")
        n = int(input("Enter a prime number: "))

    print(f"Selected value of n (Client): {n}")

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = '127.0.0.1'
    port = 8080

    client_socket.connect((host, port))

    client_socket.send(str(n).encode('utf-8'))

    g, Ya = map(int, client_socket.recv(1024).decode('utf-8').split(','))
    print(f"Received primitive root (g) from Server: {g}")
    print(f"Received public key (Ya) from Server: {Ya}")

    Xb = random.randint(1, n - 1)

    Yb = pow(g, Xb, n)

    client_socket.send(str(Yb).encode('utf-8'))

    k = pow(Ya, Xb, n)
    print(f"Shared secret key (Client): {k}")

    client_socket.close()

if __name__ == '__main__':
    diffie_hellman_client()
