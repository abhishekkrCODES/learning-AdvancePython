# ==========================================
# 7. STRING SLICING
# ==========================================

print("\nSTRING SLICING")

text = "PYTHON"

print(text[0:3])   # PYT
print(text[2:5])   # THO
print(text[:4])    # PYTH
print(text[2:])    # THON
print(text[:])     # PYTHON
print(text[-4:-1]) # YHO
print(text[::2])   # PTO
print(text[::-1])  # NOHTYP (Reverse string)

# ==========================================
# 8. STRING REPETITION
# ==========================================

print("\nSTRING REPETITION")

text = "Python "

print(text * 3)    # Python Python Python


# ==========================================
# 9. STRING IMMUTABILITY
# ==========================================

print("\nSTRING IMMUTABILITY")

text = "Python"

# Strings cannot be changed directly.

# text[0] = "J"    # TypeError

# Instead, create a new string.

text = "J" + text[1:]

print(text)        # Jython

