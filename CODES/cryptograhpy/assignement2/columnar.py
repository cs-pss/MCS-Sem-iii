# Assignment 2(b): Columnar Transposition Cipher

def get_order(key):
    return sorted(range(len(key)), key=lambda i: (key[i], i))


def columnar_encrypt(text, key):
    text = ''.join(ch for ch in text.upper() if ch.isalpha())

    columns = len(key)

    # Add X padding
    while len(text) % columns != 0:
        text += 'X'

    rows = len(text) // columns

    matrix = []

    for i in range(rows):
        matrix.append(
            list(text[i * columns:(i + 1) * columns])
        )

    order = get_order(key)

    cipher = ""

    for col in order:
        for row in range(rows):
            cipher += matrix[row][col]

    return cipher


def columnar_decrypt(cipher, key):
    columns = len(key)
    rows = len(cipher) // columns

    matrix = [[''] * columns for _ in range(rows)]

    order = get_order(key)

    index = 0

    for col in order:
        for row in range(rows):
            matrix[row][col] = cipher[index]
            index += 1

    plaintext = ""

    for row in range(rows):
        plaintext += ''.join(matrix[row])

    return plaintext


# Input
plaintext = input("Enter plaintext: ")
key = input("Enter keyword: ").upper()

encrypted = columnar_encrypt(plaintext, key)
decrypted = columnar_decrypt(encrypted, key)

print("\nPlaintext :", plaintext)
print("Encrypted :", encrypted)
print("Decrypted :", decrypted)