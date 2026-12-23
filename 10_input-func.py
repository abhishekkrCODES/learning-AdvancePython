
# ==========================================
# PYTHON USER INPUT.
# ==========================================

# User input allows us to take data from the user.
# The input() function is used to accept user input.


# ==========================================
# 1. BASIC USER INPUT
# ==========================================

print("BASIC USER INPUT")

name = input("Enter your name: ")

print("Hello", name)
print("Welcome to Python!")


# ==========================================
# 2. INPUT WITH DIFFERENT DATA TYPES
# ==========================================

print("\nINPUT WITH DIFFERENT DATA TYPES")

# By default, input() always returns a string. so we use typecasting

name = input("Enter your name: ")       # str
age = int(input("Enter your age: "))    # int
height = float(input("Enter your height: "))  # float

print(name)
print(age)
print(height)


# ==========================================
# 3. TAKING MULTIPLE INPUTS
# ==========================================

print("\nMULTIPLE INPUTS")

# Using split() to separate input values

x, y = input("Enter two values separated by space: ").split()

print("First value:", x)
print("Second value:", y)

# ==========================================
# 4. USER INPUT WITH EVAL() (AVOID)
# ==========================================

# eval() evaluates Python expressions.
# It can execute unsafe code from user input.
# Avoid using eval() for normal input handling.

# Example:
# result = eval(input("Enter an expression: "))
# print(result)
