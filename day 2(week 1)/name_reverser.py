# Ask the user for their name and remove extra spaces at both ends
name = input("Enter your name: ").strip()

# Validate: an empty name makes no sense for this program
if not name:
    print("Error: name cannot be empty.")
else:
    print("Reversed :", name[::-1])   # [::-1] slices the whole string backwards
    print("Uppercase:", name.upper())
    print("Length   :", len(name))     # len() counts every character