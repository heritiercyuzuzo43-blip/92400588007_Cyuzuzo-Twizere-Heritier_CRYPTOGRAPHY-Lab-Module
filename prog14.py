def encrypt_rail_fence(text, rails):
    # Create a matrix for the rails
    fence = [['\n' for _ in range(len(text))] for _ in range(rails)]

    direction_down = False
    row = 0

    for col in range(len(text)):
        # Change direction at the top or bottom rail
        if row == 0 or row == rails - 1:
            direction_down = not direction_down

        fence[row][col] = text[col]

        # Move up or down
        if direction_down:
            row += 1
        else:
            row -= 1

    # Read the matrix row by row
    encrypted_text = ""
    for i in range(rails):
        for j in range(len(text)):
            if fence[i][j] != '\n':
                encrypted_text += fence[i][j]

    return encrypted_text


def decrypt_rail_fence(cipher, rails):
    # Create a matrix
    fence = [['\n' for _ in range(len(cipher))] for _ in range(rails)]

    direction_down = None
    row = 0

    # Mark the positions where characters will be placed
    for col in range(len(cipher)):
        if row == 0:
            direction_down = True
        elif row == rails - 1:
            direction_down = False

        fence[row][col] = '*'

        if direction_down:
            row += 1
        else:
            row -= 1

    # Fill the marked positions with cipher characters
    index = 0
    for i in range(rails):
        for j in range(len(cipher)):
            if fence[i][j] == '*' and index < len(cipher):
                fence[i][j] = cipher[index]
                index += 1

    # Read the matrix in zigzag order
    decrypted_text = ""
    row = 0
    direction_down = None

    for col in range(len(cipher)):
        if row == 0:
            direction_down = True
        elif row == rails - 1:
            direction_down = False

        decrypted_text += fence[row][col]

        if direction_down:
            row += 1
        else:
            row -= 1

    return decrypted_text


# Main Program
text = input("Enter the message: ")
rails = int(input("Enter the number of rails: "))

encrypted = encrypt_rail_fence(text, rails)

print("\nEncrypted Text:", encrypted)

decrypted = decrypt_rail_fence(encrypted, rails)

print("Decrypted Text:", decrypted)
