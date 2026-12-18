password = input("Create a password: ")

# Start by assuming each rule is not met, then look for proof
has_digit = False
has_upper = False

# Loop through each character and test it
for char in password:
    if char.isdigit():
        has_digit = True
    if char.isupper():
        has_upper = True

# Rule 1: minimum length
long_enough = len(password) >= 8

# Report every failed rule so the user knows exactly what to fix
if long_enough and has_digit and has_upper:
    print("Strong password accepted.")
else:
    print("Password rejected:")
    if not long_enough:
        print(" - Must be at least 8 characters long.")
    if not has_digit:
        print(" - Must contain at least one digit.")
    if not has_upper:
        print(" - Must contain at least one uppercase letter.")