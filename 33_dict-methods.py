data = {
    "name": "Abhishek",
    "age": 21,
    "branch": "CSE"
}

# 10. Iterating Through a Dictionary

# Using for loop (keys)
for key in data:
    print(key)

# Printing values
for value in data.values():
    print(value)

# Printing keys and values
for key, value in data.items():
    print(key, ":", value)


# 11. Copying a Dictionary

original = {
    "a": 10,
    "b": 20,
    "c": 30
}

copy_dict = original.copy()
print("Copied Dictionary:", copy_dict)


# 12. Combining Dictionaries

dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

# Using update()
combined = dict1.copy()
combined.update(dict2)

print("Combined:", combined)

# Using ** unpacking
combined2 = {**dict1, **dict2}
print(combined2)


# 13. Dictionary with Different Data Types

details = {
    "name": "Abhishek",
    "age": 21,
    "marks": 85.5,
    "passed": True,
    "subjects": ["Python", "DBMS", "DSA"]
}

print(details)


# 14. Nested Dictionary
# Dictionary inside another dictionary

students = {
    "student1": {
        "name": "Abhishek",
        "age": 21
    },

    "student2": {
        "name": "Anish",
        "age": 22
    }
}

print(students["student1"])
print(students["student1"]["name"])
print(students["student2"]["age"])


# 15. Dictionary Comprehension

squares = {x: x**2 for x in range(1, 6)}

print("Squares:", squares)

# Even numbers with conditions
even = {
    x: x**2
    for x in range(1, 11)
    if x % 2 == 0
}

print("Even Squares:", even)


# 16. Creating Dictionary Using zip()

names = ["Abhishek", "Anish", "Ayushi"]
ages = [21, 22, 20]

students = dict(zip(names, ages))

print(students)


# 17. Creating Dictionary Using fromkeys()

keys = ["name", "age", "branch"]

new_dict = dict.fromkeys(keys, "Unknown")

print(new_dict)


# 18. setdefault() Method

student = {
    "name": "Abhishek",
    "age": 21
}

# If key exists, returns its value
print(student.setdefault("name", "Anish"))

# If key does not exist, adds it
print(student.setdefault("city", "Indore"))

print(student)


# 19. Dictionary Length and Type

print("Length:", len(student))
print("Type:", type(student))


# 20. Sorting Dictionary

marks = {
    "Python": 85,
    "DBMS": 90,
    "DSA": 75
}

# Sorting by keys
sorted_keys = dict(sorted(marks.items()))

print("Sorted by Keys:", sorted_keys)

# Sorting by values
sorted_values = dict(
    sorted(marks.items(), key=lambda item: item[1])
)

print("Sorted by Values:", sorted_values)


# 21. Finding Maximum and Minimum Values

numbers = {
    "a": 10,
    "b": 50,
    "c": 30
}

print("Maximum:", max(numbers.values()))
print("Minimum:", min(numbers.values()))
print("Total:", sum(numbers.values()))


# 22. Dictionary Key-Value Unpacking

student = {
    "name": "Abhishek",
    "age": 21,
    "branch": "CSE"
}

name, age, branch = student.values()

print(name)
print(age)
print(branch)


# 23. Dictionary with User Input

student_data = {}

name = input("Enter student name: ")
roll = input("Enter roll number: ")
branch = input("Enter branch: ")

student_data["name"] = name
student_data["roll"] = roll
student_data["branch"] = branch

print("Student Details:", student_data)


# ==========================================
#          END OF DICTIONARY
# ==========================================
