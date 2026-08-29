from cryptography.fernet import Fernet

# Generate a secret key
key = Fernet.generate_key()

# Create Fernet object using the key
cipher = Fernet(key)

# Take message from user
message = input("Enter the message: ")

# Encrypt the message
encrypted_message = cipher.encrypt(message.encode())

# Decrypt the message
decrypted_message = cipher.decrypt(encrypted_message).decode()

# Display results
print("\nSecret Key:", key.decode())
print("Original Message:", message)
print("Encrypted Message:", encrypted_message.decode())
print("Decrypted Message:", decrypted_message)
