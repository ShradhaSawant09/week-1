
# ==========================================
# PROJECT 3: SORTING USING LAMBDA
# ==========================================

# List of dictionaries containing student details
students = [
    {"name": "Rahul", "marks": 80},
    {"name": "Shradha", "marks": 95},
    {"name": "Amit", "marks": 70},
    {"name": "Priya", "marks": 90}
]


# Function 1: Sort students by marks
def sort_by_marks(student_list):

    # Sort using the marks field
    result = sorted(
        student_list,
        key=lambda student: student["marks"]
    )

    return result


# Function 2: Sort students by name
def sort_by_name(student_list):

    # Sort alphabetically using the name field
    result = sorted(
        student_list,
        key=lambda student: student["name"]
    )

    return result


# Function 3: Display student details
def display_students(student_list):

    for student in student_list:

        print(
            "Name:", student["name"],
            "| Marks:", student["marks"]
        )


# Main function
def main():

    print("===== STUDENT RECORDS =====")

    print("\nOriginal student list:")
    display_students(students)

    # Sort by marks
    print("\nStudents sorted by marks:")
    marks_result = sort_by_marks(students)
    display_students(marks_result)

    # Sort by name
    print("\nStudents sorted by name:")
    name_result = sort_by_name(students)
    display_students(name_result)


# Run the program
if __name__ == "__main__":
    main()
