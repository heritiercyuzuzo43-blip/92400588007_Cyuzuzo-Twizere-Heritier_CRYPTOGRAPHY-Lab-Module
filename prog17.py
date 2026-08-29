# Diffie-Hellman Key Exchange Algorithm

# Publicly agreed values
p = int(input("Enter a prime number (p): "))
g = int(input("Enter a primitive root (g): "))

# Private keys (secret)
a = int(input("Enter Alice's private key: "))
b = int(input("Enter Bob's private key: "))

# Calculate public keys
A = (g ** a) % p
B = (g ** b) % p

print("\nAlice's Public Key:", A)
print("Bob's Public Key:", B)

# Calculate the shared secret key
alice_secret = (B ** a) % p
bob_secret = (A ** b) % p

print("\nAlice's Shared Secret Key:", alice_secret)
print("Bob's Shared Secret Key:", bob_secret)

# Verify that both keys are the same
if alice_secret == bob_secret:
    print("\nKey Exchange Successful!")
    print("Shared Secret Key:", alice_secret)
else:
    print("\nKey Exchange Failed!")
