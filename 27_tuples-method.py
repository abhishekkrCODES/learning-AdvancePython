# 10. Tuple Methods
values = (10, 20, 30, 10, 40, 10)

print(values.count(10))  # Count occurrences
print(values.index(30))  # Find element index


# 11. Combining Tuples
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

combined = tuple1 + tuple2
print("Combined:", combined)


# 12. Repeating a Tuple
print((1, 2) * 3)


# 13. Nested Tuples
matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

print(matrix[0])       # First inner tuple
print(matrix[1][2])    # Element 6


# 14. Tuple Unpacking
student = ("Abhishek", 21, "CSE")

name, age, branch = student

print(name)
print(age)
print(branch)


# 15. Extended Tuple Unpacking
numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print("First:", first)
print("Middle:", middle)
print("Last:", last)


# 16. Converting List into Tuple
my_list = [10, 20, 30, 40]

my_tuple = tuple(my_list)

print(my_tuple)
print(type(my_tuple))


# 17. Converting Tuple into List
my_tuple = (10, 20, 30, 40)

my_list = list(my_tuple)

print(my_list)
print(type(my_list))


# 18. Sorting a Tuple
numbers = (50, 20, 40, 10, 30)

sorted_numbers = sorted(numbers)

print("Original:", numbers)
print("Sorted:", sorted_numbers)

# sorted() returns a list, not a tuple.


# 19. Minimum, Maximum and Sum
marks = (85, 90, 75, 95, 80)

print("Minimum:", min(marks))
print("Maximum:", max(marks))
print("Total:", sum(marks))


# 20. Finding Tuple Length and Data Type
fruits = ("Apple", "Banana", "Mango", "Orange")
print("Length:", len(fruits))
print("Type:", type(fruits))


# 21. Deleting a Tuple
my_tuple = (10, 20, 30)

del my_tuple

# print(my_tuple)  # NameError


# ==========================================
#             END OF TUPLE
# ==========================================
