
# -----------------------------------------
# PROJECT 2: LETTER FREQUENCY COUNTER
# -----------------------------------------

# Ask the user to enter a word
word = input("Enter a word: ")

# Convert the word into lowercase
# This makes A and a count as the same letter
word = word.lower()

# Create an empty dictionary
letter_count = {}

# Loop through every letter in the word
for letter in word:

    # Check whether the letter already exists
    if letter in letter_count:

        # Increase its count by 1
        letter_count[letter] += 1

    else:

        # If the letter is new, start counting from 1
        letter_count[letter] = 1


# Display the result
print("\n===== LETTER FREQUENCY =====")

# Loop through the dictionary
for letter, count in letter_count.items():

    # Print each letter and its frequency
    print(letter, ":", count)
