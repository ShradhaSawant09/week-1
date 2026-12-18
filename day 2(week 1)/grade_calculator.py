# Read the score as a number; float() accepts decimals like 87.5
try:
    score = float(input("Enter your score (0-100): "))
except ValueError:
    # Runs if the user types letters instead of a number
    print("Error: please enter a valid number.")
else:
    # Reject scores outside the valid range
    if score < 0 or score > 100:
        print("Error: score must be between 0 and 100.")
    else:
        # Conditions are checked top to bottom; the first True one wins
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"

        print(f"Score: {score} -> Grade: {grade}")