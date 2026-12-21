
# ==========================================
# PYTHON VARIABLES AND DATA TYPES
# ==========================================

# 1. VARIABLES
# A variable is a name used to store a value.

name = "Abhishek"
age = 21
height = 5.10
is_student = True

print("VARIABLES")
print(name)
print(age)
print(height)
print(is_student)


# ==========================================
# 2. BUILT-IN DATA TYPES IN PYTHON
# ==========================================

# A. Numeric Types

integer = 100           # int (Whole numbers)
decimal = 10.5          # float (Decimal numbers)
complex_num = 3 + 5j    # complex (Complex numbers)

# B. Boolean Type

is_passed = True        # bool (True or False)

# C. Text Type

message = "Hello Python"  # str (String / Text)

# D. Sequence Types

my_list = [10, 20, 30]          # list (Ordered, Mutable)
my_tuple = (10, 20, 30)          # tuple (Ordered, Immutable)
my_range = range(1, 6)           # range (Sequence of numbers)

# E. Mapping Type

my_dict = {
    "name": "Abhishek",
    "age": 21
}  # dict (Key-Value pairs)

# F. Set Types

my_set = {10, 20, 30}              # set (Unique values)
my_frozenset = frozenset({1, 2, 3}) # frozenset (Immutable set)

# G. None Type

my_none = None    # NoneType (Represents no value)


# ==========================================
# 3. CHECKING DATA TYPES USING type()
# ==========================================

print("\nDATA TYPES")

print(type(integer))
print(type(decimal))
print(type(complex_num))
print(type(is_passed))
print(type(message))
print(type(my_list))
print(type(my_tuple))
print(type(my_range))
print(type(my_dict))
print(type(my_set))
print(type(my_frozenset))
print(type(my_none))


