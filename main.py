from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization


message = "Coke zero is amazing".encode()

symmetric_key = Fernet.generate_key()
fernet = Fernet(symmetric_key)

Encrypted = fernet.encrypt(message)
Decrypted = fernet.decrypt(Encrypted)

print('Key:', symmetric_key)
print('Message Encrypted:', Encrypted)
print('Message Decrypted:', Decrypted)
print('Message decoded: ', Decrypted.decode())

private_key_object = rsa.generate_private_key(public_exponent=65537, key_size=2048,)
public_key_object = private_key_object.public_key()

private_pem_file = private_key_object.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.TraditionalOpenSSL,
    encryption_algorithm=serialization.NoEncryption()
)

public_pem_file = public_key_object.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

asymmetric_encrypted = public_key_object.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

asymmetric_decrypted = private_key_object.decrypt(
    asymmetric_encrypted,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("Public key used:\n", public_pem_file.decode())
print("Private key used:\n", private_pem_file.decode())
print("Encrypted message:", asymmetric_encrypted)
print("Decrypted message:", asymmetric_decrypted)
print("Message decoded:", asymmetric_decrypted.decode())
