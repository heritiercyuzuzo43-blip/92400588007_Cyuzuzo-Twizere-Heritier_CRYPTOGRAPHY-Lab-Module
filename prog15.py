import random
import string


# Generate a random key
def generate_key(length):
    return ''.join(random.choice(string.ascii_uppercase)
                   for _ in range(length))


# Encrypt the plaintext
def encrypt(plaintext, key):
    ciphertext = ""

    for i in range(len(plaintext)):
        p = ord(plaintext[i]) - ord('A')
        k = ord(key[i]) - ord('A')

        # Encryption: C = (P + K) mod 26
        c = (p + k) % 26

        ciphertext += chr(c + ord('A'))

    return ciphertext


# Decrypt the ciphertext
def decrypt(ciphertext, key):
    plaintext = ""

    for i in range(len(ciphertext)):
        c = ord(ciphertext[i]) - ord('A')
        k = ord(key[i]) - ord('A')

        # Decryption: P = (C - K) mod 26
        p = (c - k) % 26

        plaintext += chr(p + ord('A'))

    return plaintext


# Main program
plaintext = input("Enter the message: ").upper()

# Remove spaces and special characters
plaintext = ''.join(char for char in plaintext if char.isalpha())

# Generate a random key of the same length
key = generate_key(len(plaintext))

# Encrypt
ciphertext = encrypt(plaintext, key)

# Decrypt
decrypted_text = decrypt(ciphertext, key)


print("\nOriginal Message :", plaintext)
print("Random Key       :", key)
print("Encrypted Text   :", ciphertext)
print("Decrypted Text   :", decrypted_text)
