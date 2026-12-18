
# Practice 4: Find the Second Largest Number in a List

# Create a list of numbers
numbers = [10, 40, 20, 40, 30]


# STEP 1: Remove duplicate numbers

# set() removes repeated numbers from the list.
# list() converts the set back into a list.

unique = list(set(numbers))


# STEP 2: Check whether we have at least 2 different numbers

# len() counts how many items are present in the list.
# We need at least 2 different numbers to find the second largest.

if len(unique) < 2:

    print("Not enough different numbers to find a second largest.")

else:

    # METHOD 1: Using sort()

    # sort() arranges numbers from smallest to largest.
    unique.sort()

    # The index -1 gives the largest number.
    # The index -2 gives the second largest number.

    second_largest = unique[-2]

    print("Original List  :", numbers)
    print("Unique List    :", unique)
    print("Second Largest :", second_largest)


    # METHOD 2: Using a for loop without sorting

    # float("-inf") represents negative infinity.
    # It is smaller than every normal number.

    largest = float("-inf")
    second = float("-inf")

    # Check every number in the unique list.
    for n in unique:

        # If the current number is bigger than the largest:
        if n > largest:

            # Move the old largest number to second place.
            second = largest

            # Update the largest number.
            largest = n

        # Otherwise, check whether it is bigger than second.
        elif n > second:

            # Update the second largest number.
            second = n

    print("Loop Method    :", second)
