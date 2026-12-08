# Assignment 1(a): Caesar Cipher

def caesar_encrypt(text, shift):
    result = ""

    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
        elif ch.islower():
            result += chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += ch

    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


# Input
text = input("Enter plaintext: ")
shift = int(input("Enter shift value: "))

# Encryption
encrypted = caesar_encrypt(text, shift)

# Decryption
decrypted = caesar_decrypt(encrypted, shift)

print("\nPlaintext  :", text)
print("Encrypted  :", encrypted)
print("Decrypted  :", decrypted)