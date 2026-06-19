# ==========================================
# 1. Practice Dictionary, Tuple, and Set
# ==========================================

print("----- Dictionary -----")

student = {
    "Name": "Gaurang",
    "Age": 20,
    "Course": "Python"
}

print(student)
print("Student Name:", student["Name"])

print("\n----- Tuple -----")

colors = ("Red", "Green", "Blue", "Yellow")
print(colors)
print("First Color:", colors[0])

print("\n----- Set -----")

numbers = {10, 20, 30, 20, 40, 50, 10}
print(numbers)      # Duplicate values are removed

# ==========================================
# 2. Function for Basic Math Operations
# ==========================================

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero is not possible"
    return a / b

num1 = float(input("\nEnter First Number: "))
num2 = float(input("Enter Second Number: "))

print("\nAddition:", add(num1, num2))
print("Subtraction:", subtract(num1, num2))
print("Multiplication:", multiply(num1, num2))
print("Division:", divide(num1, num2))

# ==========================================
# 3. Palindrome Number Program
# ==========================================

num = int(input("\nEnter a Number to Check Palindrome: "))

original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print(original, "is a Palindrome Number")
else:
    print(original, "is Not a Palindrome Number")