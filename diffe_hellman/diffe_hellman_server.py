# Choose a prime number n and g < n where g is the primitive root of n
# User A selects Xa as his private key randomly , Xa <n
# User B selects Xb as his private key randomly , Xb <n
# User A computes his public key , Ya = g ^ Xa mod n
# User B computes his public key , Yb = g ^ Xb mod n
# Exchange their public key
# User A  computes a key called shared secret key , k = Yb^Xa mod n
# User B  computes a key called shared secret key , k = Ya^Xb mod n


import socket
import random

def find_primitive_root(n):
    required_set = {num for num in range(1, n) if gcd(num, n) == 1}
    for g in range(1, n):
        actual_set = {pow(g, powers, n) for powers in range(1, n)}
        if required_set == actual_set:
            return g
    return None

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def diffie_hellman_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = '127.0.0.1'
    port = 8080

    server_socket.bind((host, port))
    server_socket.listen(1)
    print(f"Server listening on {host}:{port}...")

    client_socket, addr = server_socket.accept()
    print(f"Connected to {addr}")

    n = int(client_socket.recv(1024).decode('utf-8'))
    print(f"Received value of n from Client: {n}")

    g = find_primitive_root(n)
    if g is None:
        print("No primitive root found for the given n.")
        client_socket.close()
        return

    print(f"Primitive root of {n} found: {g}")

    Xa = random.randint(1, n - 1)

    Ya = pow(g, Xa, n)

    client_socket.send(f"{g},{Ya}".encode('utf-8'))

    Yb = int(client_socket.recv(1024).decode('utf-8'))

    k = pow(Yb, Xa, n)
    print(f"Shared secret key (Server): {k}")

    client_socket.close()

if __name__ == '__main__':
    diffie_hellman_server()
