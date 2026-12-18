try:
    number = int(input("Enter a whole number: "))
except ValueError:
    print("Error: please enter a valid integer.")
else:
    # % gives the remainder; a remainder of 0 when dividing by 2 means even
    if number % 2 == 0:
        parity = "even"
    else:
        parity = "odd"

    # Check the sign. Zero needs its own branch.
    if number > 0:
        sign = "positive"
    elif number < 0:
        sign = "negative"
    else:
        sign = "zero"

    print(f"{number} is {parity} and {sign}.")