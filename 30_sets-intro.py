
# ==========================================
#           PYTHON SET - ONE VIEW
# ==========================================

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


# 6. Removing Elements from a Set

# remove() - Removes specified element
fruits.remove("Banana")
print(fruits)

# discard() - Removes element if present
fruits.discard("Grapes")
print(fruits)

# pop() - Removes and returns an arbitrary element
removed = fruits.pop()
print("Removed:", removed)

# clear() - Removes all elements
# fruits.clear()
# print(fruits)


# 7. Finding Length of a Set
numbers = {10, 20, 30, 40, 50}
print("Length:", len(numbers))


# 8. Membership Operators
print(20 in numbers)       # True
print(100 in numbers)      # False
print(100 not in numbers)  # True


# 9. Iterating Through a Set
for num in numbers:
    print(num)


# 10. Set Union
# Combines all unique elements

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))
print(set1 | set2)


# 11. Set Intersection
# Returns common elements

print(set1.intersection(set2))
print(set1 & set2)


# 12. Set Difference
# Elements present in set1 but not in set2

print(set1.difference(set2))
print(set1 - set2)


# 13. Symmetric Difference
# Elements present in either set, but not both

print(set1.symmetric_difference(set2))
print(set1 ^ set2)


# 14. Updating Sets

# update() - Adds elements from another iterable
set1.update(set2)
print(set1)

# intersection_update() - Keeps common elements
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.intersection_update(b)
print(a)


# difference_update() - Removes common elements
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.difference_update(b)
print(a)


# symmetric_difference_update()
a = {1, 2, 3}
b = {3, 4, 5}

a.symmetric_difference_update(b)
print(a)


# 15. Subset and Superset

x = {1, 2}
y = {1, 2, 3, 4}

print(x.issubset(y))       # True
print(y.issuperset(x))     # True


# 16. Disjoint Sets
# Sets having no common elements

a = {1, 2, 3}
b = {4, 5, 6}

print(a.isdisjoint(b))     # True


# 17. Copying a Set
original = {10, 20, 30}

copy_set = original.copy()
print("Copied Set:", copy_set)


# 18. Converting List into Set
my_list = [10, 20, 10, 30, 20, 40]

my_set = set(my_list)

print(my_set)  # Removes duplicates


# 19. Converting Set into List
my_set = {10, 20, 30, 40}

my_list = list(my_set)

print(my_list)


# 20. Set Comprehension
squares = {x**2 for x in range(1, 6)}
print("Squares:", squares)

# Even numbers
even = {x for x in range(1, 11) if x % 2 == 0}
print("Even Numbers:", even)


# 21. Finding Minimum, Maximum and Sum
marks = {85, 90, 75, 95, 80}

print("Minimum:", min(marks))
print("Maximum:", max(marks))
print("Total:", sum(marks))


# 22. Checking Data Type
print(type(fruits))


# 23. Frozenset
# An immutable version of a set

fixed_set = frozenset([10, 20, 30, 40])
print(fixed_set)

# fixed_set.add(50)  # Error: Cannot modify frozenset


# ==========================================
#             END OF SET
# ==========================================
