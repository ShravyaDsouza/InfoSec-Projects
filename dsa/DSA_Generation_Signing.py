from Crypto.PublicKey import DSA
from Crypto.Hash import SHA256
from Crypto.Signature import DSS


# this function will create a private and publice key -> save both keys in separate files and retuen the generated file names
def generate_DSA_Keypair(key_filename, passphrase):
    key = DSA.generate(2048)  # private_key
    public_key = key.publickey()  # public_key

    public_key_filename = key_filename + "_public_key_dsa.pem"
    private_key_filename = key_filename + "_private_key_dsa.pem"

    # save/export the public key
    with open(public_key_filename, "wb") as file:
        # PEM is default value as well, refer: https://pycryptodome.readthedocs.io/en/latest/src/public_key/dsa.html
        file.write(public_key.exportKey('PEM'))
        file.close()

    # save/export the private key
    with open(private_key_filename, "wb") as file:
        file.write(key.exportKey('PEM', True, passphrase))
        file.close()

    # return the generated public and private key file names
    return public_key_filename, private_key_filename


# this function will encode the message -> create the digital signature using sender private key -> sign the encoded message using the generated signature
def create_signature(message, private_key_filename, signature_filename_prefix, passphrase):
    # read/import the private key
    with open(private_key_filename, "rb") as private_key_file:
        private_key = DSA.importKey(private_key_file.read(), passphrase)

    # encode message using SHA256
    message_hash = SHA256.new(message.encode())

    # create digital signer using private key
    signer = DSS.new(private_key, 'fips-186-3')
    # sign the message and generate a digital signature
    DSA_signature = signer.sign(message_hash)

    signature_key_filename = signature_filename_prefix + "_signature_dsa.dsa"

    # save/export the generated Digital Signature
    with open(signature_key_filename, "wb") as file:
        file.write(DSA_signature)
        file.close()

    # return the generated Digital Signature file name
    return signature_key_filename


# prefix helps in identifying the keys
DSA_key_filename_prefix = "kbp"

# generate the public and private keys, we have also used a passphrase for extra protection
public_key_filename, private_key_filename = generate_DSA_Keypair(DSA_key_filename_prefix, 'MyPassphrase')
print("Public key filename: ", public_key_filename)
print("Private key filename: ", private_key_filename)

# This is the message which needs to be signed using a Digital Signature - and then verified in next step
text = "Secret Message"

# Create the Digital Signature, same passphrase needs to be provided which was used for key pair generation
signature_key_filename = create_signature(text, private_key_filename, DSA_key_filename_prefix, 'MyPassphrase')
print("Digital Signature filename: ", signature_key_filename)

# The message is sent to the receiver alongwith the Digital Signature file and sender's Public Key
# Private key of the sender is never shared 