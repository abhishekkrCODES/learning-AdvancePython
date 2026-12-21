# ==========================================
# 1. TYPE CONVERSION (TYPE CASTING)
# ==========================================
print("\nTYPE CONVERSION")

a = 10
b = 5.5
c = "100"

print(float(a))    # int to float -> 10.0
print(int(b))      # float to int -> 5
print(str(a))      # int to string -> "10"
print(int(c))      # string to int -> 100
print(complex(a))  # int to complex -> (10+0j)
print(bool(a))     # int to bool -> True

# Other conversions

print(list((1, 2, 3)))       # tuple to list
print(tuple([1, 2, 3]))      # list to tuple
print(set([1, 2, 2, 3]))     # list to set (duplicates removed)

# ==========================================
# 2. VARIABLE ASSIGNMENT METHODS
# ==========================================

# Single variable assignment
student = "Abhishek"

# Multiple variable assignment
a, b, c = 10, 20, 30

# Same value to multiple variables
p = q = r = 50

print(a, b, c)
print(p, q, r)