
# ==========================================
# PROJECT 5: NUMBER GUESSING GAME
# ==========================================

import random


# Function 1: Generate a random number
def generate_number():

    # Select a random number between 1 and 100
    return random.randint(1, 100)


# Function 2: Check the user's guess
def check_guess(guess, secret_number):

    if guess < secret_number:

        return "Too low!"

    elif guess > secret_number:

        return "Too high!"

    else:

        return "Correct!"


# Function 3: Start the game
def play_game():

    # Generate the secret number
    secret_number = generate_number()

    # Count the attempts
    attempts = 0

    print("\nI have selected a number between 1 and 100.")

    # Continue until the user guesses correctly
    while True:

        guess = int(input("Enter your guess: "))

        attempts += 1

        # Check the guess
        result = check_guess(guess, secret_number)

        print(result)

        # Stop if the answer is correct
        if result == "Correct!":

            print("Congratulations!")
            print("Total attempts:", attempts)

            break


# Main function
def main():

    print("===== NUMBER GUESSING GAME =====")

    # Ask whether the user wants to play
    while True:

        choice = input("\nDo you want to play? (yes/no): ").lower()

        if choice == "yes":

            play_game()

        elif choice == "no":

            print("Thank you for playing!")
            break

        else:

            print("Please enter yes or no.")


# Run the program
if __name__ == "__main__":
    main()
