
# Practice 1: Largest, Smallest, Sum and Average
# Without using max() or min()

numbers = [12, 45, 7, 23, 56]

# Assume the first number is both largest and smallest
largest = numbers[0]
smallest = numbers[0]

# Start total from zero
total = 0

# Check every number in the list
for n in numbers:

    # Find the largest number
    if n > largest:
        largest = n

    # Find the smallest number
    if n < smallest:
        smallest = n

    # Calculate the total
    total += n

# Calculate the average
average = total / len(numbers)

# Display the results
print("Numbers  :", numbers)
print("Largest  :", largest)
print("Smallest :", smallest)
print("Sum      :", total)
print("Average  :", average)
