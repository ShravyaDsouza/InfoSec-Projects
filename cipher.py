import string
import numpy as np


def rail():
    print("Welcome to the Rail Fence Cipher")
    while True:
        choice = input("Enter\n(E) To encrypt\n(D) To decrypt\n").lower()
        if choice == "e":
            plain_text = input("Enter the Original Message: ")
            rail_key = int(input("Enter the Rail Key: "))
            cipher_text = ""

            # Create an empty rail matrix
            rail = [['' for _ in range(len(plain_text))] for _ in range(rail_key)]

            row, step = 0, 1
            col = 0

            # Populate the rail matrix
            for char in plain_text:
                rail[row][col] = char
                col += 1
                if row == 0:
                    step = 1
                elif row == rail_key - 1:
                    step = -1
                row += step

            # Construct the cipher text
            for row in rail:
                for char in row:
                    if char:
                        cipher_text += char

            print("Cipher Text:", cipher_text)

        elif choice == "d":
            cipher_text = input("Enter the Encrypted Message: ")
            rail_key = int(input("Enter the Rail Key: "))
            plain_text = ""

            # Create an empty rail matrix
            rail = [['' for _ in range(len(cipher_text))] for _ in range(rail_key)]

            row, step = 0, 1
            col = 0

            # Populate the rail matrix with placeholders
            for i in range(len(cipher_text)):
                rail[row][col] = '*'
                col += 1
                if row == 0:
                    step = 1
                elif row == rail_key - 1:
                    step = -1
                row += step

            # Fill the rail matrix with cipher text
            index = 0
            for i in range(rail_key):
                for j in range(len(cipher_text)):
                    if rail[i][j] == '*' and index < len(cipher_text):
                        rail[i][j] = cipher_text[index]
                        index += 1

            # Read the matrix in zigzag manner to construct the plain text
            row, step = 0, 1
            for col in range(len(cipher_text)):
                plain_text += rail[row][col]
                if row == 0:
                    step = 1
                elif row == rail_key - 1:
                    step = -1
                row += step

            print("Original Text:", plain_text)

        else:
            print("Invalid choice! Please enter 'E' to encrypt or 'D' to decrypt.")

        c = input('Do you wish to continue Rail Fence Cipher? (y/n)').lower()
        if c == 'n':
            break

def caesar():
    print("Welcome to the Caesar Cipher")
    while True:
        choice = input("Enter\n(E) To encrypt\n(D) To decrypt\n").lower()
        if choice == "e":
            plain_text = input("Enter the Original Message: ")
            shift_key = int(input("Enter the Shift Key: "))
            cipher_text = ""
            for char in plain_text:
                if char.isalpha():  # Check if the character is alphabetic
                    ascii_alpha = ord(char)
                    if char.islower():
                        e = (ascii_alpha - ord('a') + shift_key) % 26 + ord('a')
                    else:
                        e = (ascii_alpha - ord('A') + shift_key) % 26 + ord('A')
                    cipher_alpha = chr(e)
                else:
                    cipher_alpha = char  # Non-alphabetic characters remain unchanged
                cipher_text += cipher_alpha
            print("Cipher Text:", cipher_text)
        elif choice == "d":
            cipher_text = input("Enter the Encrypted Message: ")
            shift_key = int(input("Enter the Shift Key: "))
            plain_text = ""
            for char in cipher_text:
                if char.isalpha():  # Check if the character is alphabetic
                    ascii_alpha = ord(char)
                    if char.islower():
                        e = (ascii_alpha - ord('a') - shift_key) % 26 + ord('a')
                    else:
                        e = (ascii_alpha - ord('A') - shift_key) % 26 + ord('A')
                    cipher_alpha = chr(e)
                else:
                    cipher_alpha = char  # Non-alphabetic characters remain unchanged
                plain_text += cipher_alpha
            print("Original Text:", plain_text)
        else:
            print("Invalid choice! Please enter 'E' to encrypt or 'D' to decrypt.")

        c = input('Do you wish to continue Caesar Cipher? (y/n)').lower()
        if c == 'n':
            break


def main():
    while True:
        choice = input('Enter\n(C) To use Caesar Cipher\n(R) To use Rail Fence Cipher\n').lower()
        if choice == 'c':
            caesar()
        elif choice == 'r':
            rail()
        else:
            print('Invalid Choice!')
        c = input('Do you wish to continue? (y/n)').lower()
        if c == 'n':
            break
        else:
            continue

if __name__ == '__main__':
    main()
