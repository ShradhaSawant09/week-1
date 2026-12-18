
# Practice 3: Reverse a List in Three Different Ways

# Create the original list
original = [1, 2, 3, 4, 5]


# WAY 1: Using reverse()

# copy() creates a separate copy of the original list.
# This protects the original list from changes.

way1 = original.copy()

# reverse() reverses the list directly.
# It changes the existing list instead of creating a new one.

way1.reverse()

print("Way 1 (.reverse())       :", way1)


# WAY 2: Using Slicing [::-1]

# [::-1] reads the list from the last item to the first.
# It creates a new reversed list.
# The original list remains unchanged.

way2 = original[::-1]

print("Way 2 (Slicing [::-1])   :", way2)


# WAY 3: Using a For Loop and insert()

# Create an empty list to store reversed items.

way3 = []

# Visit each item in the original list one by one.

for item in original:

    # insert(0, item) adds the item at position 0.
    # Every new item is added at the beginning.
    # This gradually reverses the list.

    way3.insert(0, item)

print("Way 3 (Loop + insert)    :", way3)


# BONUS: Using reversed()

# reversed() returns an iterator that reads items backwards.
# list() converts that iterator into a new list.

way4 = list(reversed(original))

print("Bonus (reversed())       :", way4)


# Display the original list to confirm it is unchanged.

print("Original List            :", original)
