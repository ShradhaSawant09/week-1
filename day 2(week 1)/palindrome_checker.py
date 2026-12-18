word = input("Enter a word or phrase: ")

# Normalize: lowercase it and remove spaces so "Never odd or even" works too
cleaned = word.lower().replace(" ", "")

if not cleaned:
    print("Error: input cannot be empty.")
# A palindrome reads the same forwards and backwards
elif cleaned == cleaned[::-1]:
    print(f'"{word}" is a palindrome.')
else:
    print(f'"{word}" is NOT a palindrome.')