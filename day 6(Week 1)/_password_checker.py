
# ==========================================
# PROJECT 4: PASSWORD CHECKER
# ==========================================


# Function to check password length
def check_length(password):

    if len(password) >= 8:
        return True

    return False


# Function to check uppercase letters
def check_uppercase(password):

    for character in password:

        if character.isupper():
            return True

    return False


# Function to check lowercase letters
def check_lowercase(password):

    for character in password:

        if character.islower():
            return True

    return False


# Function to check numbers
def check_number(password):

    for character in password:

        if character.isdigit():
            return True

    return False


# Function to check special characters
def check_special(password):

    for character in password:

        if not character.isalnum():
            return True

    return False


# Main password validation function
def check_password(password):

    # Check all password requirements
    if not check_length(password):
        print("Password must contain at least 8 characters.")
        return False

    if not check_uppercase(password):
        print("Password needs an uppercase letter.")
        return False

    if not check_lowercase(password):
        print("Password needs a lowercase letter.")
        return False

    if not check_number(password):
        print("Password needs a number.")
        return False

    if not check_special(password):
        print("Password needs a special character.")
        return False

    return True


# Main function
def main():

    print("===== PASSWORD CHECKER =====")

    # Get password from user
    password = input("Enter your password: ")

    # Validate password
    if check_password(password):

        print("Password is strong!")

    else:

        print("Please try another password.")


# Start the program
if __name__ == "__main__":
    main()
