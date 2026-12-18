
# Project 4: Sum of Digits

print("SUM OF DIGITS CALCULATOR")

number = int(input("Enter a number: "))

# Handle negative numbers
number = abs(number)

total = 0

# Extract each digit
while number > 0:

    digit = number % 10

    total = total + digit

    number = number // 10

print(f"\nSum of digits = {total}")

print("Calculation completed!")
