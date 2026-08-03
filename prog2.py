# Define the function to perform calculations
def calculate_operations(a, b):
    add = a + b
    sub = a - b
    mul = a * b
    
    # Check for division by zero
    if b != 0:
        div = a / b
    else:
        div = "Undefined (Cannot divide by zero)"
        
    return add, sub, mul, div

# Take inputs from the user and convert to float
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Call the function and unpack the returned values
addition, subtraction, multiplication, division = calculate_operations(num1, num2)

# Print the results
print("\n--- Results ---")
print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
