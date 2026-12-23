
fruits = ["Apple", "Grapes", "Mango", "Orange"]

# 5. Adding Elements
fruits.append("Papaya")           # Add at end
fruits.insert(1, "Watermelon")    # Add at index
fruits.extend(["Kiwi", "Cherry"]) # Add multiple
print("After Adding:", fruits)


# 6. Removing Elements
fruits.remove("Mango")  # Remove specified value
fruits.pop(1)           # Remove using index
fruits.pop()            # Remove last element
del fruits[0]           # Delete using index
print("After Removing:", fruits)

# fruits.clear()        # Remove all elements


# 7. Finding Length
numbers = [10, 20, 30, 40, 50]
print("Length:", len(numbers))


# 8. Membership Operators
print(20 in numbers)       # True
print(100 in numbers)      # False
print(100 not in numbers)  # True


# 9. Iterating Through a List
for num in numbers:
    print(num)

for i in range(len(numbers)):
    print(numbers[i])


# 10. List Methods
values = [40, 10, 30, 20, 10]

values.sort()              # Ascending order
print(values)

values.sort(reverse=True)  # Descending order
print(values)

values.reverse()           # Reverse list
print(values)

print(values.count(10))    # Count occurrences
print(values.index(20))    # Find index


# 11. Copying a List
original = [1, 2, 3, 4]
copy_list = original.copy()
print(copy_list)


# 12. Combining Lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]

combined = list1 + list2
print(combined)


# 13. Repeating a List
print([1, 2] * 3)


# 14. Nested Lists
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])
print(matrix[1][2])


# 15. List Comprehension
squares = [x**2 for x in range(1, 6)]
print("Squares:", squares)

even = [x for x in range(1, 11) if x % 2 == 0]
print("Even Numbers:", even)


# 16. Min, Max and Sum
marks = [85, 90, 75, 95, 80]

print("Minimum:", min(marks))
print("Maximum:", max(marks))
print("Total:", sum(marks))


# 17. Sorting Without Modifying Original List
numbers = [5, 2, 8, 1, 3]

sorted_numbers = sorted(numbers)

print("Original:", numbers)
print("Sorted:", sorted_numbers)


# 18. Converting into a List
text = "PYTHON"
print(list(text))

my_tuple = (10, 20, 30)
print(list(my_tuple))


# 19. Checking Data Type
print(type(fruits))


# 20. List Unpacking
student = ["Abhishek", 21, "CSE"]

name, age, branch = student

print(name)
print(age)
print(branch)


# ==========================================
#              END OF LIST
# ==========================================
