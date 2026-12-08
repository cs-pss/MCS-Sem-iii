# Assignment 4: RSA Encryption and Decryption
# Requires: pip install rsa

import rsa


# Accept user input
username = input("Enter username: ")
password = input("Enter password: ")


# Generate RSA keys
public_key, private_key = rsa.newkeys(1024)


# Convert password into bytes
password_bytes = password.encode()


# Encryption using public key
encrypted_password = rsa.encrypt(
    password_bytes,
    public_key
)


# Decryption using private key
decrypted_password = rsa.decrypt(
    encrypted_password,
    private_key
).decode()


# Display result
print("\n----- RSA RESULT -----")

print("Username           :", username)
print("Password           :", password)

print("Encrypted password :", encrypted_password)

print("Decrypted password :", decrypted_password)