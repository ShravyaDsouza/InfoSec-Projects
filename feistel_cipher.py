def xor(a, b):
    return ''.join(chr(ord(x) ^ ord(y)) for x, y in zip(a, b))


def encrypt(plaintext, k1, k2):
    n = len(plaintext)
    l0 = plaintext[:n // 2]
    r0 = plaintext[n // 2:]

    # First round with key k1
    l1 = r0
    r1 = xor(l0, xor(r0, k1))

    # Second round with key k2
    l2 = r1
    r2 = xor(l1, xor(r1, k2))

    ciphertext = l2 + r2
    return ciphertext


def decrypt(ciphertext, k1, k2):
    n = len(ciphertext)
    l2 = ciphertext[:n // 2]
    r2 = ciphertext[n // 2:]

    # Second round with key k2 (reversed)
    r1 = l2
    l1 = xor(r2, xor(r1, k2))

    # First round with key k1 (reversed)
    r0 = l1
    l0 = xor(r1, xor(r0, k1))

    plaintext = l0 + r0
    return plaintext


def feistel_cipher(k1, k2):
    plaintext = input("Enter the original plain text: ")

    if len(plaintext)/2 == len(k1) and len(plaintext)/2 == len(k2):
        ciphertext = encrypt(plaintext, k1, k2)
        print(f"Ciphertext: {ciphertext}")

        decrypted_text = decrypt(ciphertext, k1, k2)
        print(f"Decrypted text: {decrypted_text}")
    else:
        print("Error: Keys must be the same length as the plaintext.")
        main()


def main():
    key1 = input("Enter the first key: ")
    key2 = input("Enter the second key: ")

    feistel_cipher(key1, key2)


if __name__ == '__main__':
    main()
