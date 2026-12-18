
# Project 2: Multiplication Table Generator

print("MULTIPLICATION TABLE GENERATOR")

# Get number from user
number = int(input("Enter a number: "))

# Print multiplication table
print(f"\nMultiplication Table of {number}")

for i in range(1, 11):

    result = number * i

    print(f"{number} x {i} = {result}")

print("\nTable generated successfully!")
