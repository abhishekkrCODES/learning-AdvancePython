
# ==========================================
# PYTHON STRINGS
# ==========================================

# A string is a sequence of characters enclosed
# within single, double, or triple quotes.

"""
Characteristics of Strings:
1. Strings are ordered (maintain sequence).
2. Strings are immutable (cannot be changed after creation).
3. Strings allow duplicate characters.
4. Strings support indexing (positive and negative).
5. Strings support slicing.
6. Strings can contain letters, numbers and special characters.
7. Strings are iterable (can be accessed using loops).
"""


# ==========================================
# 1. CREATING STRINGS
# ==========================================

print("CREATING STRINGS")

a = 'Hello'                  # Single quotes
b = "Python"                 # Double quotes
c = """Welcome to Python"""  # Triple double quotes

print(a)
print(b)
print(c)

# ==========================================
# 2. MULTILINE STRINGS
# ==========================================

print("\nMULTILINE STRINGS")

message = """Hello Abhishek,
Welcome to Python Programming.
Let's learn strings."""

print(message)


# ==========================================
# 3. STRING INDEXING
# ==========================================

print("\nSTRING INDEXING")

text = "PYTHON"

print(text[0])    # P (Positive indexing)
print(text[1])    # Y
print(text[2])    # T
print(text[-1])   # N (Negative indexing)
print(text[-2])   # O
print(text[-3])   # H

# ==========================================
# 4. STRING LENGTH
# ==========================================

print("\nSTRING LENGTH")

text = "Python Programming"

print(len(text))   # 18

# ==========================================
# 5. STRING CONCATENATION
# ==========================================

print("\nSTRING CONCATENATION")

a = "Hello"
b = "Python"

result = a + " " + b

print(result)      # Hello Python

# ==========================================
# 6. LOOPING THROUGH A STRING
# ==========================================

print("\nLOOPING THROUGH STRING")

text = "PYTHON"

for char in text:
    print(char)







