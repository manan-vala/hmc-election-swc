from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

def encrypt(pk):
    public_key = serialization.load_pem_public_key(pk)