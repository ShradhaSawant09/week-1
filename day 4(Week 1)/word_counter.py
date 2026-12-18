
# Practice 5: Word Counter - Total Words and Unique Words


# STEP 1: Ask the user to enter a sentence

sentence = input("Enter a sentence: ")


# STEP 2: Convert the sentence into lowercase and split it into words

# lower() converts all letters into lowercase.
# This makes "Hello" and "hello" count as the same word.

# split() separates the sentence into individual words.
# It creates a list of words.

words = sentence.lower().split()


# STEP 3: Remove punctuation from the words

# Create an empty list to store cleaned words.

cleaned = []

# Check every word one by one.

for word in words:

    # strip() removes the specified punctuation marks
    # from the beginning and end of each word.

    clean_word = word.strip(".,!?;:\"'")

    # append() adds the cleaned word to our new list.

    cleaned.append(clean_word)


# STEP 4: Find unique words

# set() removes duplicate words.
# Only one copy of each word is kept.

unique_words = set(cleaned)


# STEP 5: Count total words and unique words

# len() counts the total number of words.
total_words = len(cleaned)

# len() also counts how many unique words are present.
total_unique_words = len(unique_words)


# STEP 6: Display the results

print("\n----- WORD COUNTER RESULTS -----")

print("Original Sentence    :", sentence)
print("Cleaned Words        :", cleaned)
print("Number of Words      :", total_words)
print("Number of Unique Words:", total_unique_words)
