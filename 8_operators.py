
# ==========================================
# PYTHON OPERATORS
# ==========================================

# Operators are special symbols or keywords used
# to perform operations on variables and values.


# ==========================================
# 1. ARITHMETIC OPERATORS
# ==========================================

a = 10
b = 3

print("ARITHMETIC OPERATORS")

print(a + b)    # Addition          -> 13
print(a - b)    # Subtraction       -> 7
print(a * b)    # Multiplication    -> 30
print(a / b)    # Division          -> 3.333...
print(a // b)   # Floor Division    -> 3
print(a % b)    # Modulus           -> 1
print(a ** b)   # Exponentiation    -> 1000


# ==========================================
# 2. ASSIGNMENT OPERATORS
# ==========================================

print("\nASSIGNMENT OPERATORS")

x = 10           # Assign
print(x)

x += 5           # x = x + 5
print(x)         # 15

x -= 3           # x = x - 3
print(x)         # 12

x *= 2           # x = x * 2
print(x)         # 24

x /= 4           # x = x / 4
print(x)         # 6.0

x = 10
x //= 3          # x = x // 3
print(x)         # 3

x = 10
x %= 3           # x = x % 3
print(x)         # 1

x = 2
x **= 3          # x = x ** 3
print(x)         # 8


# ==========================================
# 3. COMPARISON / RELATIONAL OPERATORS
# ==========================================

a = 10
b = 5

print("\nCOMPARISON OPERATORS")

print(a == b)    # Equal to          -> False
print(a != b)    # Not equal to      -> True
print(a > b)     # Greater than      -> True
print(a < b)     # Less than         -> False
print(a >= b)    # Greater or equal  -> True
print(a <= b)    # Less or equal     -> False


# ==========================================
# 4. LOGICAL OPERATORS
# ==========================================

a = True
b = False

print("\nLOGICAL OPERATORS")

print(a and b)   # AND -> True if both are True
print(a or b)    # OR  -> True if at least one is True
print(not a)     # NOT -> Reverses the result


# ==========================================
# 5. BITWISE OPERATORS
# ==========================================

a = 5
b = 3

print("\nBITWISE OPERATORS")

print(a & b)     # AND        -> 1
print(a | b)     # OR         -> 7
print(a ^ b)     # XOR        -> 6
print(~a)        # NOT        -> -6
print(a << 1)    # Left shift -> 10
print(a >> 1)    # Right shift-> 2


