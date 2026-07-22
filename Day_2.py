# Day 2 - Python Basics

# Variables
name = "Samarth S Maidaragi"
age = 20
cgpa = 8.56
is_intern = True

print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)
print("Intern:", is_intern)

print("\n--- Operators ---")
a = 15
b = 4

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

print("\n--- Conditional Statement ---")
marks = 85

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
else:
    print("Grade: B")

print("\n--- For Loop ---")
for i in range(1, 6):
    print("Number:", i)

print("\n--- While Loop ---")
count = 1
while count <= 3:
    print("Count:", count)
    count += 1

print("\n--- Function ---")

def greet(name):
    return f"Welcome to Data Science, {name}!"

print(greet(name))