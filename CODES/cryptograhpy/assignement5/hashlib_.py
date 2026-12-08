# Assignment 5(b): MD5 and SHA using hashlib

import hashlib

# Input
text = input("Enter text: ")

# Convert text to bytes
data = text.encode()

# MD5
md5_hash = hashlib.md5(data).hexdigest()

# SHA-1
sha1_hash = hashlib.sha1(data).hexdigest()

# SHA-256
sha256_hash = hashlib.sha256(data).hexdigest()

print("\n----- MESSAGE DIGEST -----")

print("Original Text :", text)

print("MD5           :", md5_hash)

print("SHA-1         :", sha1_hash)

print("SHA-256       :", sha256_hash)