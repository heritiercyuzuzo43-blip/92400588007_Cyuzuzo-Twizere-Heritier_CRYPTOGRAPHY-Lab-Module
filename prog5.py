def check_even_odd(number):
    # If a number is perfectly divisible by 2, the remainder is 0
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Take integer input from the user
num = int(input("Enter an integer: "))

# Call the function and get the result
result = check_even_odd(num)

# Print the final result
print(f"The number {num} is {result}.")
