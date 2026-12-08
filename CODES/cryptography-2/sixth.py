
# Diffie-Hellman Key Exchange

print("DIFFIE-HELLMAN KEY EXCHANGE")
print("---------------------------")

# Public values
p = int(input("Enter prime number (p): "))
g = int(input("Enter primitive root (g): "))

# Private keys
a = int(input("Enter Alice's private key: "))
b = int(input("Enter Bob's private key: "))

# Calculate public keys
A = (g ** a) % p
B = (g ** b) % p

print("\nAlice's Public Key:", A)
print("Bob's Public Key:", B)

# Calculate shared secret keys
alice_key = (B ** a) % p
bob_key = (A ** b) % p

print("\nAlice's Shared Key:", alice_key)
print("Bob's Shared Key:", bob_key)

# Check whether keys are same
if alice_key == bob_key:
    print("\nKey Exchange Successful!")
    print("Shared Secret Key:", alice_key)
else:
    print("\nKey Exchange Failed!")

