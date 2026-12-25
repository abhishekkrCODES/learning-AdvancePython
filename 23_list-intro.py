
# ==========================================
#          PYTHON LIST - ONE VIEW
# ==========================================

"""
Characteristics of Lists:
1. Lists are ordered.
2. Lists are mutable (can be changed after creation).
3. Lists allow duplicate elements.
4. Lists support indexing (positive and negative).
5. Lists support slicing.
6. Lists can store different data types.
7. Lists are iterable.
8. Lists allow adding and removing elements.
"""

# 1. Creating a List
fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Original List:", fruits)


# 2. Accessing Elements (Indexing)
print(fruits[0])       # First element
print(fruits[1])       # Second element
print(fruits[-1])      # Last element


# 3. List Slicing
print(fruits[1:3])     # Index 1 to 2
print(fruits[:2])      # First two elements
print(fruits[2:])      # From index 2 to end
print(fruits[::-1])    # Reverse list


# 4. Updating Elements
fruits[1] = "Grapes"
print("Updated:", fruits)


