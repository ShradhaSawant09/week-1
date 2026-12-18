
# -----------------------------------------
# PROJECT 1: STUDENT MARKS MANAGEMENT SYSTEM
# -----------------------------------------

# Create a dictionary containing 5 students and their marks

students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78,
    "Sneha": 95,
    "Rohan": 88
}

# Display all students and their marks
print("===== STUDENT MARKS =====")

for name, marks in students.items():

    # Print student name and marks
    print(name, ":", marks)


# Find the student with the highest marks

top_student = max(students, key=students.get)

# Get the highest marks
top_marks = students[top_student]

print("\n===== TOP SCORER =====")

print("Student Name:", top_student)
print("Highest Marks:", top_marks)


# Calculate the total marks of all students

total_marks = sum(students.values())

# Count the number of students
total_students = len(students)

# Calculate the class average
average = total_marks / total_students

print("\n===== CLASS AVERAGE =====")

print("Total Marks:", total_marks)
print("Number of Students:", total_students)
print("Class Average:", round(average, 2))
