# ==========================================
# 9. EVEN OR ODD NUMBER
# ==========================================

print("\nEVEN OR ODD")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# ==========================================
# 10. CHECK VOTING ELIGIBILITY
# ==========================================

print("\nVOTING ELIGIBILITY")

age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")


# ==========================================
# 11. FIND THE LARGEST OF TWO NUMBERS
# ==========================================

print("\nLARGEST OF TWO NUMBERS")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is greater.")
elif b > a:
    print(b, "is greater.")
else:
    print("Both numbers are equal.")


# ==========================================
# 12. FIND THE LARGEST OF THREE NUMBERS
# ==========================================

print("\nLARGEST OF THREE NUMBERS")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print(a, "is the largest.")
elif b >= a and b >= c:
    print(b, "is the largest.")
else:
    print(c, "is the largest.")


# ==========================================
# 13. CHECK LEAP YEAR
# ==========================================

print("\nLEAP YEAR")

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")


# ==========================================
# 14. SIMPLE CALCULATOR USING IF-ELIF
# ==========================================

print("\nSIMPLE CALCULATOR")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Result:", a + b)
elif operator == "-":
    print("Result:", a - b)
elif operator == "*":
    print("Result:", a * b)
elif operator == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero.")
else:
    print("Invalid operator.")


# ==========================================
# 15. PASS OR FAIL WITH MARKS VALIDATION
# ==========================================

print("\nPASS OR FAIL")

marks = float(input("Enter your marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks.")
elif marks >= 33:
    print("Congratulations! You passed.")
else:
    print("Sorry! You failed.")


# ==========================================
# END OF PROGRAM
# ==========================================
