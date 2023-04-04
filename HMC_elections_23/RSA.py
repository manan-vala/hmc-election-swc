from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

# Takes public key and message in bytes
def encrypt(public_key, message):
    public_key = serialization.load_pem_public_key(public_key)
    ciphertext = public_key.encrypt(
        message,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return ciphertext.hex()

# Takes private key in bytes and ciphertext in hex string
def decrypt(private_key, ciphertext, password=None):
    ciphertext=bytes.fromhex(ciphertext)
    private_key = serialization.load_pem_private_key(
        private_key,
        password=password,
    )
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return plaintext