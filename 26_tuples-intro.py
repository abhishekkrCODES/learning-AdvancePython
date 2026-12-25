
# ==========================================
#          PYTHON TUPLE - ONE VIEW
# ==========================================

"""
Characteristics of Tuples:
1. Tuples are ordered.
2. Tuples are immutable (cannot be changed after creation).
3. Tuples allow duplicate elements.
4. Tuples support indexing (positive and negative).
5. Tuples support slicing.
6. Tuples can store different data types.
7. Tuples are iterable.
8. Tuples generally have fewer built-in methods than lists.

"""

# 1. Creating a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")
print("Original Tuple:", fruits)


# 2. Creating Different Types of Tuples
numbers = (10, 20, 30, 40)
mixed = ("Abhishek", 21, 85.5, True)

print(numbers)
print(mixed)


# 3. Creating a Single Element Tuple
single = (10,)
print(single)
print(type(single))  # Tuple

# Without comma, it is not a tuple
value = (10)
print(type(value))   # Integer


# 4. Accessing Elements (Indexing)
print(fruits[0])      # First element
print(fruits[1])      # Second element
print(fruits[-1])     # Last element
print(fruits[-2])     # Second last element


# 5. Tuple Slicing
print(fruits[1:3])    # Index 1 to 2
print(fruits[:2])     # First two elements
print(fruits[2:])     # From index 2 to end
print(fruits[::-1])   # Reverse tuple


# 6. Tuple Immutability
# Tuples cannot be modified after creation.

# fruits[0] = "Grapes"  # TypeError


# 7. Finding Length
print("Length:", len(fruits))


# 8. Membership Operators
print("Apple" in fruits)       # True
print("Kiwi" in fruits)        # False
print("Kiwi" not in fruits)    # True


# 9. Iterating Through a Tuple

# Using for loop
for fruit in fruits:
    print(fruit)

# Using range()
for i in range(len(fruits)):
    print(fruits[i])


