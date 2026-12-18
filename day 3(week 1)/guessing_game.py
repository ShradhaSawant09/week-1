
# Project 6: Number Guessing Game

import random

print("=" * 40)
print("       NUMBER GUESSING GAME")
print("=" * 40)

# Computer selects a random number
secret_number = random.randint(1, 100)

# Initialize attempt counter
attempts = 0

print("\nI have selected a number between 1 and 100.")
print("Try to guess the correct number!")

# Start the game
while True:

    try:
        # Get user's guess
        guess = int(input("\nEnter your guess: "))

        # Check valid range
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        # Increase attempt counter
        attempts += 1

        # Compare user's guess
        if guess < secret_number:

            print("Try a HIGHER number!")

        elif guess > secret_number:

            print("Try a LOWER number!")

        else:

            print("\nCongratulations! You guessed correctly!")

            print(f"The correct number was {secret_number}.")

            print(f"Total attempts: {attempts}")

            break

    except ValueError:

        print("Invalid input! Please enter a whole number.")

print("\nThank you for playing!")
