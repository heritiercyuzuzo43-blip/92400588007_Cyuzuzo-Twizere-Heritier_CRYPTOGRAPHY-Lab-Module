from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# Take plaintext from user
plaintext = input("Enter the plaintext: ")

# DES key must be exactly 8 bytes (8 characters)
key = input("Enter an 8-character key: ").encode()

if len(key) != 8:
    print("Error: DES key must be exactly 8 characters.")
else:
    # Create DES cipher object
    cipher = DES.new(key, DES.MODE_ECB)

    # Encrypt the plaintext
    encrypted_data = cipher.encrypt(
        pad(plaintext.encode(), DES.block_size)
    )

    print("\nEncrypted Text (Hex):", encrypted_data.hex())

    # Create cipher object again for decryption
    cipher = DES.new(key, DES.MODE_ECB)

    # Decrypt the ciphertext
    decrypted_data = unpad(
        cipher.decrypt(encrypted_data),
        DES.block_size
    )

    print("Decrypted Text:", decrypted_data.decode())
