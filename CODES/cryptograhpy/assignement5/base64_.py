# Assignment 5(c): Base64 Encoding and Decoding

import base64

# Input
text = input("Enter text: ")

# Encoding
encoded = base64.b64encode(text.encode()).decode()

# Decoding
decoded = base64.b64decode(encoded).decode()

print("\nOriginal Text :", text)
print("Base64 Encoded :", encoded)
print("Base64 Decoded :", decoded)