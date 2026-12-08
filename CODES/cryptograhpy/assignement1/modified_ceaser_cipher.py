# Assignment 1(b): Modified Caesar Cipher

def modified_caesar_encrypt(text, shifts):
    result = ""
    index = 0

    for ch in text:
        if ch.isalpha():
            shift = shifts[index % len(shifts)]

            if ch.isupper():
                result += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
            else:
                result += chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))

            index += 1
        else:
            result += ch

    return result


def modified_caesar_decrypt(text, shifts):
    result = ""
    index = 0

    for ch in text:
        if ch.isalpha():
            shift = shifts[index % len(shifts)]

            if ch.isupper():
                result += chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
            else:
                result += chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))

            index += 1
        else:
            result += ch

    return result


# Input
text = input("Enter plaintext: ")

shift_input = input(
    "Enter shift values separated by space (example: 5 6 8): "
)

shifts = list(map(int, shift_input.split()))

# Encryption
encrypted = modified_caesar_encrypt(text, shifts)

# Decryption
decrypted = modified_caesar_decrypt(encrypted, shifts)

print("\nPlaintext  :", text)
print("Encrypted  :", encrypted)
print("Decrypted  :", decrypted)