def check_divisibility_by_7(number):
    # If the remainder is 0 when divided by 7, it is divisible
    if number % 7 == 0:
        return "is divisible by 7"
    else:
        return "is NOT divisible by 7"

# Take integer input from the user
num = int(input("Enter an integer: "))

# Call the function and get the result
result = check_divisibility_by_7(num)

# Print the final result
print(f"The number {num} {result}.")
