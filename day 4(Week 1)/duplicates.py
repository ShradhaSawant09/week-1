
# Practice 2: Remove Duplicates from a List Using a Set

items = [1, 2, 2, 3, 4, 4, 4, 5, 1]

# Convert the list into a set to remove duplicates
unique_items = list(set(items))

# Display the original and unique lists
print("Original List       :", items)
print("Without Duplicates  :", unique_items)


# Bonus: Remove duplicates while keeping the original order

seen = set()
ordered_unique = []

# Check each item in the original list
for item in items:

    # Check whether the item is already present
    if item not in seen:

        # Add the item to the set
        seen.add(item)

        # Add the item to the new list
        ordered_unique.append(item)


# Display the result
print("Order Preserved     :", ordered_unique)
