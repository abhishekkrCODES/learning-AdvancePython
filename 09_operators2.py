# ==========================================
# 6. MEMBERSHIP OPERATORS
# ==========================================

numbers = [10, 20, 30, 40]

print("\nMEMBERSHIP OPERATORS")

print(20 in numbers)       # True
print(50 in numbers)       # False
print(50 not in numbers)   # True
print(10 not in numbers)   # False


# ==========================================
# 7. IDENTITY OPERATORS
# ==========================================

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print("\nIDENTITY OPERATORS")

print(a is b)        # True (Same object)
print(a is c)        # False (Different objects)
print(a is not c)    # True (Different objects)

# '==' checks values.
# 'is' checks object identity.

print(a == c)        # True (Same values)


# ==========================================
# 8. OPERATOR PRECEDENCE
# ==========================================

print("\nOPERATOR PRECEDENCE")

result = 10 + 5 * 2
print(result)        # 20 (Multiplication first)

result = (10 + 5) * 2
print(result)        # 30 (Brackets first)

result = 2 ** 3 + 4
print(result)        # 12 (Exponentiation first)


# ==========================================
# 9. TERNARY / CONDITIONAL EXPRESSION
# ==========================================

print("\nTERNARY OPERATOR")

age = 21

result = "Adult" if age >= 18 else "Minor"

print(result)        # Adult


# ==========================================
# 10. WALRUS OPERATOR (:=)
# ==========================================

print("\nWALRUS OPERATOR")

if (n := 10) > 5:
    print(n)         # 10

# Assigns a value and returns that value
# within an expression.


# ==========================================
# END OF PROGRAM
# ==========================================
