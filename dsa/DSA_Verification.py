from Crypto.PublicKey import DSA
from Crypto.Hash import SHA256
from Crypto.Signature import DSS


# this function will verify the message using Digital Signature file and Public Key of the sender
def verify_signature(public_key_filename, message, signature_key_filename):
    # read/import the public key of the sender
    with open(public_key_filename, "rb") as public_key_file:
        public_key = DSA.importKey(public_key_file.read())

    # read/import the Digital Signature File
    with open(signature_key_filename, "rb") as signature_key_file:
        DSA_signature = signature_key_file.read()

    # encode the plain message
    message_hash = SHA256.new(message.encode())

    # create a DSA verifier
    verifier = DSS.new(public_key, 'fips-186-3')

    try:
        # verify the messsage using the Digital Signature and verifier created using sender's public key
        verifier.verify(message_hash, DSA_signature)
        print("Verification is successful")
    except ValueError:
        print("Verification failed")


# Sender sends three infomation points to the receiver
# 1. public key of sender
# 2. Digital Signature for the sent message
# 3. the message itself
public_key_filename = "kbp_public_key_dsa.pem"
signature_key_filename = "kbp_signature_dsa.dsa"
text = "Secret Message"

# Verify if the digital signature is valid i.e. was signed using sender's private key
verify_signature(public_key_filename, text, signature_key_filename)