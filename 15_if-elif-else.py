
# ==========================================
# PYTHON CONDITIONAL STATEMENTS (IF-ELSE)
# ==========================================

# Conditional statements are used to execute
# different blocks of code based on conditions.


# ==========================================
# 1. SIMPLE IF STATEMENT
# ==========================================

print("SIMPLE IF")

age = 21

if age >= 18:
    print("You are eligible to vote.")

# Executes only when the condition is True.


# ==========================================
# 2. IF-ELSE STATEMENT
# ==========================================

print("\nIF-ELSE")

age = 16

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# if    -> Executes when condition is True.
# else  -> Executes when condition is False.


# ==========================================
# 3. IF-ELIF-ELSE STATEMENT
# ==========================================

print("\nIF-ELIF-ELSE")

marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 33:
    print("Grade D")
else:
    print("Fail")

# elif means else if.
# Multiple conditions can be checked.


# ==========================================
# 4. NESTED IF STATEMENT
# ==========================================

print("\nNESTED IF")

age = 21
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed.")
    else:
        print("ID card required.")
else:
    print("Entry not allowed.")

# An if statement inside another if statement
# is called a nested if statement.


# ==========================================
# 5. IF WITH LOGICAL OPERATORS
# ==========================================

print("\nLOGICAL OPERATORS WITH IF")

age = 21
marks = 80

# AND operator
if age >= 18 and marks >= 33:
    print("Eligible.")

# OR operator
if age >= 18 or marks >= 90:
    print("At least one condition is True.")

# NOT operator
is_absent = False

if not is_absent:
    print("Student is present.")


# ==========================================
# 6. SHORTHAND IF
# ==========================================

print("\nSHORTHAND IF")

age = 21

if age >= 18: print("Adult")

# Single-line if statement.


# ==========================================
# 7. SHORTHAND IF-ELSE (TERNARY)
# ==========================================

print("\nTERNARY OPERATOR")

age = 16

result = "Adult" if age >= 18 else "Minor"

print(result)

# Syntax:
# value_if_true if condition else value_if_false


# ==========================================
# 8. IF-ELIF WITH USER INPUT
# ==========================================

print("\nUSER INPUT WITH IF-ELIF")

number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")


