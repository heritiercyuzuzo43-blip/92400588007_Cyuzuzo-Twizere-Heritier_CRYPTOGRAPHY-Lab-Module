def calculate_simple_interest(principal, rate, time):
    # Calculate simple interest
    si = (principal * rate * time) / 100
    return si

# Take inputs from the user
p = float(input("Enter the principal amount (P): "))
r = float(input("Enter the rate of interest (R%): "))
t = float(input("Enter the time period in years (T): "))

# Call the function
interest = calculate_simple_interest(p, r, t)
total_amount = p + interest

# Print the results
print("\n--- Investment Details ---")
print(f"Principal Amount: {p}")
print(f"Interest Rate: {r}%")
print(f"Time Period: {t} years")
print(f"Simple Interest Earned: {interest:.2f}")
print(f"Total Amount (Principal + Interest): {total_amount:.2f}")
