import hashlib
def md5():
    # md5 will produce 128 bit output value
    input1 = input("Enter the first file path:")
    hash_obj1 = hashlib.md5(input1.encode())
    print(hash_obj1.hexdigest())

    input2 = input("Enter the second file path: ")
    hash_obj2 = hashlib.md5(input2.encode())
    print(hash_obj2.hexdigest())

    if hash_obj1.hexdigest() == hash_obj2.hexdigest():
        print("Integrity is maintained")
    else:
        print("Integrity is compromised")

def sha():
    # sha1 will produce 160 bit output value
    input1 = input("Enter the first file path:")
    sha_obj1 = hashlib.sha256(input1.encode())
    print(sha_obj1.hexdigest())
    input2 = input("Enter the second file path:")
    sha_obj2 = hashlib.sha256(input2.encode())
    print(sha_obj2.hexdigest())

    if sha_obj1.hexdigest() == sha_obj2.hexdigest():
        print("Integrity is maintained")
    else:
        print("Integrity is compromised")

def main():
    while True:
        choice = int(input("Enter 1)To implement integrity using SHA\nEnter 2)To implement integrity using MD5"))
        if choice == 1:
            sha()
        elif choice == 2:
            md5()
        else:
            print("Invalid choice")

        c = input("Do you wish to continue?(y/n)").lower()
        if c != 'n':
            continue
        else:
            break

if __name__ == "__main__":
    main()
