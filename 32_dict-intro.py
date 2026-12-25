
# ==========================================
#       PYTHON DICTIONARY - ONE VIEW
# ==========================================
''' 
(Important dictionary characteristics)
1. Key-value pairs: Data is stored in key: value format.
2. Mutable: You can add, update and delete elements.
3. Ordered: Maintains insertion order (Python 3.7+).
4. Unique keys: Duplicate keys are not allowed; a later value 
        overwrites an earlier one.
5. Keys must be hashable: Strings, numbers and tuples containing hashable
        elements can be keys. Lists and sets cannot be keys.
'''

# 1. Creating a Dictionary
student = {
    "name": "Abhishek",
    "age": 21,
    "branch": "CSE",
    "marks": 85
}

print("Original Dictionary:", student)


# 2. Creating an Empty Dictionary
empty_dict = {}
print(empty_dict)

# Another way
empty_dict2 = dict()
print(empty_dict2)


# 3. Accessing Dictionary Values

print(student["name"])       # Access using key
print(student["age"])

# get() - Access value safely
print(student.get("branch"))
print(student.get("city"))   # Returns None

# Providing a default value
print(student.get("city", "Not Available"))


# 4. Adding New Elements
student["city"] = "Indore"
student["college"] = "PIEMR"

print("After Adding:", student)


# 5. Updating Dictionary Elements

student["age"] = 22
student["marks"] = 90

print("After Updating:", student)

# update() - Update multiple values
student.update({
    "age": 21,
    "marks": 95
})

print(student)


# 6. Removing Elements

# pop() - Removes specified key
student.pop("age")
print(student)

# popitem() - Removes last inserted item
student.popitem()
print(student)

# del - Deletes a particular key
del student["marks"]
print(student)

# clear() - Removes all elements
# student.clear()
# print(student)


# 7. Finding Length of Dictionary
print("Length:", len(student))


# 8. Checking Key Exists or Not

print("name" in student)       # True
print("age" in student)        # False
print("city" not in student)   # False


# 9. Dictionary Methods

data = {
    "name": "Abhishek",
    "age": 21,
    "branch": "CSE"
}

# keys() - Returns all keys
print(data.keys())

# values() - Returns all values
print(data.values())

# items() - Returns key-value pairs
print(data.items())


