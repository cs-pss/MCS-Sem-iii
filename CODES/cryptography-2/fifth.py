
def make_matrix(key):
    key = key.upper().replace("J", "I")
    letters = ""

    # Add keyword letters
    for ch in key:
        if ch.isalpha() and ch not in letters:
            letters += ch

    # Add remaining letters
    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in letters:
            letters += ch

    # Make 5 x 5 matrix
    matrix = []
    for i in range(0, 25, 5):
        matrix.append(letters[i:i+5])

    return matrix


def position(matrix, ch):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == ch:
                return i, j


def encrypt(text, matrix):
    text = text.upper().replace("J", "I")
    text = "".join(ch for ch in text if ch.isalpha())

    # Make pairs
    pairs = []
    i = 0

    while i < len(text):
        a = text[i]

        if i + 1 < len(text) and text[i + 1] != a:
            b = text[i + 1]
            i += 2
        else:
            b = "X"
            i += 1

        pairs.append(a + b)

    # Encrypt pairs
    cipher = ""

    for a, b in pairs:
        r1, c1 = position(matrix, a)
        r2, c2 = position(matrix, b)

        # Same row
        if r1 == r2:
            cipher += matrix[r1][(c1 + 1) % 5]
            cipher += matrix[r2][(c2 + 1) % 5]

        # Same column
        elif c1 == c2:
            cipher += matrix[(r1 + 1) % 5][c1]
            cipher += matrix[(r2 + 1) % 5][c2]

        # Rectangle rule
        else:
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]

    return cipher


# Main program
key = input("Enter keyword: ")
text = input("Enter plain text: ")

matrix = make_matrix(key)

print("\nKeyword Matrix:")
for row in matrix:
    print(" ".join(row))

cipher = encrypt(text, matrix)

print("\nCipher Text:", cipher)

