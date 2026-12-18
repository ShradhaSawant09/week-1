#sum, difference , product , quotient of two numbers
a = float (input("Enter the first number= "))
b = float (input("enter the second number"))

print(f"Sum: {a + b}")
print(f"Difference: {a - b}")
print(f"Product: {a * b}")

#guard against dividing by zero
if b  !=0:
    print(f"Quotient: {a/b}")
else:
    print("Quotient: cant divide by zero")