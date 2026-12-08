text = input("Enter a string: ")
xor_with_0 = ""
for ch in text:
    xor_with_0 += chr(ord(ch) ^ 0)

print("After XOR with 0:", xor_with_0)
xor_with_1 = ""
for ch in text:
    xor_with_1 += chr(ord(ch) ^ 1)

print("After XOR with 1:", xor_with_1)