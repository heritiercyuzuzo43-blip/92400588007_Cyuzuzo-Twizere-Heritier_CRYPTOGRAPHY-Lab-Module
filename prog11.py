from pycipher import Railfence
plaintext = input("Enter message: ")
rails = int(input("Enter number of rails: "))
cipher = Railfence(rails)
ciphertext = cipher.encipher(plaintext)
print("Encrypted:", ciphertext)
decrypted = cipher.decipher(ciphertext)
print("Decrypted:",decrypted)
