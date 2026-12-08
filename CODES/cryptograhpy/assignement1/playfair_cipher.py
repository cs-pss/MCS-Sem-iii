# Assignment 1(c): Playfair Cipher

def create_matrix(key):
    key = key.upper().replace("J", "I")

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    letters = ""

    # Add key characters
    for ch in key:
        if ch.isalpha() and ch not in letters:
            letters += ch

    # Add remaining alphabet
    for ch in alphabet:
        if ch not in letters:
            letters += ch

    matrix = []

    for i in range(0, 25, 5):
        matrix.append(list(letters[i:i + 5]))

    return matrix


def find_position(matrix, char):
    char = char.upper()

    if char == 'J':
        char = 'I'

    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col


def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = ''.join(ch for ch in text if ch.isalpha())

    result = ""
    i = 0

    while i < len(text):
        first = text[i]

        if i + 1 == len(text):
            result += first + "X"
            i += 1

        else:
            second = text[i + 1]

            if first == second:
                result += first + "X"
                i += 1
            else:
                result += first + second
                i += 2

    return result


def playfair_encrypt(text, matrix):
    text = prepare_text(text)

    result = ""

    for i in range(0, len(text), 2):
        a = text[i]
        b = text[i + 1]

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        # Same row
        if r1 == r2:
            result += matrix[r1][(c1 + 1) % 5]
            result += matrix[r2][(c2 + 1) % 5]

        # Same column
        elif c1 == c2:
            result += matrix[(r1 + 1) % 5][c1]
            result += matrix[(r2 + 1) % 5][c2]

        # Rectangle
        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


def playfair_decrypt(text, matrix):
    result = ""

    text = ''.join(ch for ch in text.upper() if ch.isalpha())

    for i in range(0, len(text), 2):
        a = text[i]
        b = text[i + 1]

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        # Same row
        if r1 == r2:
            result += matrix[r1][(c1 - 1) % 5]
            result += matrix[r2][(c2 - 1) % 5]

        # Same column
        elif c1 == c2:
            result += matrix[(r1 - 1) % 5][c1]
            result += matrix[(r2 - 1) % 5][c2]

        # Rectangle
        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


# Input
key = input("Enter keyword: ")
plaintext = input("Enter plaintext: ")

matrix = create_matrix(key)

print("\nPlayfair Matrix:")

for row in matrix:
    print(" ".join(row))

encrypted = playfair_encrypt(plaintext, matrix)
decrypted = playfair_decrypt(encrypted, matrix)

print("\nPlaintext :", plaintext)
print("Encrypted :", encrypted)
print("Decrypted :", decrypted)