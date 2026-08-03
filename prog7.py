# Take two inputs from the user
a = input("Enter value for variable A: ")
b = input("Enter value for variable B: ")

print(f"\nBefore swapping: A = {a}, B = {b}")

# Swap values without using a 3rd variable
a, b = b, a

print(f"After swapping: A = {a}, B = {b}")
