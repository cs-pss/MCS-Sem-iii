# Assignment 5(a): Encryption/Decryption using cryptocode

import cryptocode

# Input
text = input("Enter text: ")
key = input("Enter secret key: ")

# Encryption
encrypted = cryptocode.encrypt(text, key)

# Decryption
decrypted = cryptocode.decrypt(encrypted, key)

print("\nOriginal Text :", text)
print("Encrypted Text:", encrypted)
print("Decrypted Text:", decrypted)