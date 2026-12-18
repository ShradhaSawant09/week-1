"""Project 2: average of any number of values using *args."""


def calculate_average(*numbers):
    """Return the average of the numbers, or None if none are given."""
    if not numbers:                # avoids dividing by zero
        return None
    return sum(numbers) / len(numbers)   # numbers is a tuple


def main():
    """Show different ways of calling the function."""
    print(calculate_average(10, 20, 30))     # 20.0
    print(calculate_average(5, 15))          # 10.0
    print(calculate_average())               # None

    marks = [70, 85, 90]
    print(calculate_average(*marks))         # * unpacks the list


if __name__ == "__main__":
    main()