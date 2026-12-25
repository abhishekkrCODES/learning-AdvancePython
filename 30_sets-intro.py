
# ==========================================
#           PYTHON SET - ONE VIEW
# ==========================================

# no duplication,Unindexed,Unique elements, unordered , mutable
# 1. Creating a Set
fruits = {"Apple", "Banana", "Mango", "Orange"}
print("Original Set:", fruits)


# 2. Creating Different Types of Sets
numbers = {10, 20, 30, 40}
mixed = {"Abhishek", 21, 85.5, True}

print(numbers)
print(mixed)


# 3. Creating an Empty Set
empty_set = set()
print(type(empty_set))  # Set

# Empty curly braces create a dictionary
empty_dict = {}
print(type(empty_dict)) # Dictionary


# 4. Duplicate Values in a Set
values = {10, 20, 10, 30, 20, 40}
print(values)  # Duplicates are automatically removed


# 5. Adding Elements to a Set

# add() - Adds one element
fruits.add("Pineapple")
print(fruits)

# update() - Adds multiple elements
fruits.update(["Papaya", "Kiwi"])
print(fruits)


