def find_factorial(n):
    # Factorial is not defined for negative numbers
    if n < 0:
        return "Error! Factorial does not exist for negative numbers."
    # Factorial of 0 and 1 is always 1
    elif n == 0 or n == 1:
        return 1
    else:
        factorial = 1
        # Loop from 1 up to n (inclusive)
        for i in range(1, n + 1):
            factorial = factorial * i
        return factorial

# Take input from the user and convert to an integer
num = int(input("Enter an integer: "))

# Call the function and get the result
result = find_factorial(num)

# Print the output
print(f"The factorial of {num} is: {result}")
