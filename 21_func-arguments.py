
# ==========================================
# PYTHON FUNCTION ARGUMENTS
# ==========================================


# 1. POSITIONAL ARGUMENTS
# Values are assigned according to their position.

def student(name, age):
    print("Name:", name)
    print("Age:", age)

student("Abhishek", 21)


# 2. KEYWORD ARGUMENTS
# Values are passed using parameter names.

def student_details(name, age):
    print("Name:", name)
    print("Age:", age)

student_details(age=21, name="Abhishek")


# 3. DEFAULT ARGUMENTS
# Default values are used when no argument is provided.

def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Abhishek")


# 4. VARIABLE-LENGTH ARGUMENTS (*args)
# Accepts multiple positional arguments.
# args stores values in a tuple.

def add_numbers(*args):
    print("Arguments:", args)
    print("Type:", type(args))

    total = 0

    for number in args:
        total += number

    print("Total:", total)

add_numbers(10, 20, 30, 40)


# 5. VARIABLE-LENGTH KEYWORD ARGUMENTS (**kwargs)
# Accepts multiple keyword arguments.
# kwargs stores values in a dictionary.

def student_info(**kwargs):
    print("Student Information:", kwargs)
    print("Type:", type(kwargs))

    for key, value in kwargs.items():
        print(key, ":", value)

student_info(
    name="Abhishek",
    age=21,
    course="B.Tech CSE",
    city="Indore"
)


# 6. COMBINING DIFFERENT ARGUMENT TYPES

def employee(name, age=21, *skills, **details):
    print("Name:", name)
    print("Age:", age)
    print("Skills:", skills)
    print("Other Details:", details)

employee(
    "Abhishek",
    21,
    "Python",
    "C++",
    "SQL",
    city="Indore",
    role="Student"
)
