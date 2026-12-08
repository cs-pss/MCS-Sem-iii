# Assignment 2(a): Rail Fence Cipher

def rail_fence_encrypt(text, rails):
    if rails == 1:
        return text

    fence = [[] for _ in range(rails)]

    row = 0
    direction = 1

    for ch in text:
        fence[row].append(ch)

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    result = ""

    for rail in fence:
        result += ''.join(rail)

    return result


def rail_fence_decrypt(cipher, rails):
    if rails == 1:
        return cipher

    length = len(cipher)

    pattern = []
    row = 0
    direction = 1

    for i in range(length):
        pattern.append(row)

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    counts = [pattern.count(i) for i in range(rails)]

    fence = []
    index = 0

    for count in counts:
        fence.append(list(cipher[index:index + count]))
        index += count

    result = ""
    positions = [0] * rails

    for r in pattern:
        result += fence[r][positions[r]]
        positions[r] += 1

    return result


# Input
text = input("Enter plaintext: ")
rails = int(input("Enter number of rails: "))

encrypted = rail_fence_encrypt(text, rails)
decrypted = rail_fence_decrypt(encrypted, rails)

print("\nPlaintext :", text)
print("Encrypted :", encrypted)
print("Decrypted :", decrypted)