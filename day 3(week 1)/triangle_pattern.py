
# Project 5: Triangle Pattern

print("TRIANGLE PATTERN PROGRAM")

rows = int(input("Enter the number of rows: "))

# Outer loop controls rows
for i in range(1, rows + 1):

    # Inner loop prints stars
    for j in range(i):

        print("*", end="")

    # Move to the next line
    print()

print("\nPattern generated successfully!")
