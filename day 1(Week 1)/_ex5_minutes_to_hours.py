# Convert total minutes to hours and minutes
total_minutes = int(input("Total minutes: "))

hours = total_minutes // 60      # whole hours
minutes = total_minutes % 60     # leftover minutes

print(f"{total_minutes} minutes = {hours} hours and {minutes} minutes")