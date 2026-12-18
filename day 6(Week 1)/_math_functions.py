
# ==========================================
# PROJECT 1: MATH FUNCTIONS
# ==========================================

# Function 1: Check whether a number is prime
def is_prime(n):
    """
    Checks whether a number is prime.
    A prime number has exactly two factors: 1 and itself.
    """

    # Numbers smaller than 2 are not prime
    if n < 2:
        return False

    # Check whether n is divisible by any number
    for i in range(2, n):

        if n % i == 0:
            return False

    # If no number divides n, it is prime
    return True


# Function 2: Calculate factorial using recursion
def factorial(n):
    """
    Calculates factorial using recursion.
    Example: 5! = 5 * 4 * 3 * 2 * 1
    """

    # Reject negative numbers
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    # Base condition
    if n == 0 or n == 1:
        return 1

    # Recursive call
    return n * factorial(n - 1)


# Function 3: Generate Fibonacci numbers
def fibonacci(n):
    """
    Generates the first n Fibonacci numbers.
    Each number is the sum of the previous two numbers.
    """

    if n < 0:
        raise ValueError("Please enter a non-negative number.")

    # Starting Fibonacci numbers
    sequence = []
    a = 0
    b = 1

    # Generate n numbers
    for i in range(n):

        sequence.append(a)

        # Update the two numbers
        a, b = b, a + b

    return sequence


# Main function controls the program
def main():

    print("===== MATH FUNCTIONS =====")

    # Take number from user
    number = int(input("Enter a number: "))

    # Check prime number
    if is_prime(number):
        print(number, "is a prime number.")
    else:
        print(number, "is not a prime number.")

    # Calculate factorial
    if number >= 0:
        print("Factorial:", factorial(number))
    else:
        print("Factorial cannot be calculated for negative numbers.")

    # Generate Fibonacci sequence
    count = int(input("How many Fibonacci numbers do you want? "))

    print("Fibonacci sequence:", fibonacci(count))


# Execute main function
if __name__ == "__main__":
    main()
