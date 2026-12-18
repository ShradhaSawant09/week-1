
# Project 1: Number Printing Program

print("NUMBER PRINTING PROGRAM")

# 1. Print numbers from 1 to 20
print("\nNumbers from 1 to 20:")

for number in range(1, 21):
    print(number, end=" ")

# 2. Print even numbers from 1 to 20
print("\n\nEven numbers from 1 to 20:")

for number in range(2, 21, 2):
    print(number, end=" ")

# 3. Print numbers from 20 down to 1
print("\n\nNumbers from 20 down to 1:")

for number in range(20, 0, -1):
    print(number, end=" ")

print("\n\nProgram completed!")
