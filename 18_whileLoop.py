
# ==========================================
# PYTHON WHILE LOOP
# ==========================================

# A while loop repeatedly executes a block of code
# as long as the given condition is True.


# ==========================================
# 1. BASIC WHILE LOOP
# ==========================================

print("BASIC WHILE LOOP")

i = 1

while i <= 5:
    print(i)
    i += 1

# Output: 1 2 3 4 5
# i += 1 increases the value of i by 1.
# Without updating i, the loop may run forever.


# ==========================================
# 2. WHILE LOOP WITH COUNTER
# ==========================================

print("\nCOUNTER")

count = 5

while count >= 1:
    print(count)
    count -= 1

# Output: 5 4 3 2 1


# ==========================================
# 3. WHILE LOOP WITH USER INPUT
# ==========================================

print("\nUSER INPUT")

number = int(input("Enter a number: "))

i = 1

while i <= number:
    print(i)
    i += 1


# ==========================================
# 4. WHILE LOOP WITH ELSE
# ==========================================

print("\nWHILE WITH ELSE")

i = 1

while i <= 3:
    print(i)
    i += 1
else:
    print("Loop completed.")

# else executes when the condition becomes False.
# It does not execute if the loop terminates with break.



# ==========================================
# 8. NESTED WHILE LOOP
# ==========================================

print("\nNESTED WHILE LOOP")

i = 1

while i <= 3:
    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1

# A while loop inside another while loop
# is called a nested while loop.


# ==========================================
# 9. WHILE LOOP WITH IF-ELSE
# ==========================================

print("\nEVEN AND ODD NUMBERS")

i = 1

while i <= 10:
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")

    i += 1


# ==========================================
# 10. INFINITE WHILE LOOP
# ==========================================

print("\nINFINITE LOOP")

# An infinite loop runs continuously
# because its condition always remains True.

# while True:
#     print("Running forever")

# Use break to stop an infinite loop.


# ==========================================
# 11. WHILE LOOP WITH STRINGS
# ==========================================

print("\nSTRING ITERATION")

text = "PYTHON"

i = 0

while i < len(text):
    print(text[i])
    i += 1

# Accesses each character using its index.


