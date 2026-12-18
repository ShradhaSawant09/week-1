
# -----------------------------------------
# PROJECT 3: LIST COMPREHENSION
# -----------------------------------------

# Generate numbers from 1 to 20
numbers = range(1, 21)

# Create a list containing squares of all numbers
squares = [number ** 2 for number in numbers]

# Display all squares
print("===== SQUARES OF 1 TO 20 =====")

print(squares)


# Create a list containing only even squares

even_squares = [
    square for square in squares if square % 2 == 0
]

# Display only even squares
print("\n===== EVEN SQUARES =====")

print(even_squares)
