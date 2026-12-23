
# ==========================================
# PYTHON FOR LOOP
# ==========================================

# A for loop is used to repeat a block of code
# for each item in a sequence or iterable.


# ==========================================
# 1. BASIC FOR LOOP
# ==========================================

print("BASIC FOR LOOP")

for i in range(5):
    print(i)

# Output: 0 1 2 3 4
# range(5) generates numbers from 0 to 4.


# ==========================================
# 2. FOR LOOP WITH RANGE()
# ==========================================

print("\nRANGE FUNCTION")

# range(stop)

for i in range(5):
    print(i)

# range(start, stop)

for i in range(1, 6):
    print(i)

# range(start, stop, step)

for i in range(1, 11, 2):
    print(i)       # 1 3 5 7 9

# Reverse counting

for i in range(10, 0, -1):
    print(i)       # 10 to 1


# ==========================================
# 3. ITERATING THROUGH A STRING
# ==========================================

print("\nSTRING ITERATION")

text = "PYTHON"

for char in text:
    print(char)

# Each character is accessed one by one.


# ==========================================
# 4. ITERATING THROUGH A LIST
# ==========================================

print("\nLIST ITERATION")

fruits = ["Apple", "Banana", "Mango", "Orange"]

for fruit in fruits:
    print(fruit)


# ==========================================
# 5. ITERATING THROUGH A TUPLE
# ==========================================

print("\nTUPLE ITERATION")

numbers = (10, 20, 30, 40)

for num in numbers:
    print(num)


# ==========================================
# 6. ITERATING THROUGH A DICTIONARY
# ==========================================

print("\nDICTIONARY ITERATION")

student = {
    "name": "Abhishek",
    "age": 21,
    "course": "CSE"
}

# Iterate through keys

for key in student:
    print(key)

# Iterate through values

for value in student.values():
    print(value)

# Iterate through both keys and values

for key, value in student.items():
    print(key, ":", value)



# ==========================================
# (important) 8. ELSE WITH FOR LOOP
# ==========================================

print("\nELSE WITH FOR LOOP")

for i in range(1, 4):
    print(i)
else:
    print("Loop completed.")

# else executes when the loop finishes normally.
# It does not execute if the loop terminates with break.


# ==========================================
# 9. NESTED FOR LOOP
# ==========================================

print("\nNESTED FOR LOOP")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

# A loop inside another loop is called
# a nested loop.


