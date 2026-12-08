# Assignment 3: Diffie-Hellman Key Exchange

print("Diffie-Hellman Key Exchange")

# Public values
p = int(input("Enter prime number p: "))
g = int(input("Enter primitive root g: "))

# Private keys
a = int(input("Enter Alice private key: "))
b = int(input("Enter Bob private key: "))

# Public keys
A = pow(g, a, p)
B = pow(g, b, p)

# Shared secret keys
alice_secret = pow(B, a, p)
bob_secret = pow(A, b, p)

print("\nPublic values:")
print("p =", p)
print("g =", g)

print("\nAlice:")
print("Private key =", a)
print("Public key  =", A)

print("\nBob:")
print("Private key =", b)
print("Public key  =", B)

print("\nShared Secret:")
print("Alice secret =", alice_secret)
print("Bob secret   =", bob_secret)

if alice_secret == bob_secret:
    print("\nKey Exchange Successful!")
else:
    print("\nKey Exchange Failed!")