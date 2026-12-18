
# -----------------------------------------
# PROJECT 4: DICTIONARY INVERTER
# -----------------------------------------

# Create an original dictionary
student = {
    "name": "Shradha",
    "city": "Goa",
    "course": "Python"
}

# Display the original dictionary
print("Original Dictionary:")

print(student)


# Create an empty dictionary for inverted data
inverted_student = {}


# Loop through original dictionary items
for key, value in student.items():

    # Swap the key and value
    inverted_student[value] = key


# Display the inverted dictionary
print("\nInverted Dictionary:")

print(inverted_student)
