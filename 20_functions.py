
# ==========================================
# PYTHON FUNCTIONS - BASIC CONCEPTS
# ==========================================


# 1. Simple Function (Without Parameters)
def greet():
    print("Hello! Welcome to Python.")

# Calling the function
greet()


# 2. Function with Parameters
def greet_user(name):
    print("Hello", name)

greet_user("Abhishek")


# 3. Function with Return Value
def add():
    a = 10
    b = 20
    return a + b

result = add()
print("Addition:", result)


# 4. Function with Parameters and Return Value
def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Multiplication:", result)


# 5. Returning Multiple Values
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    return addition, subtraction

add, sub = calculate(20, 10)

print("Addition:", add)
print("Subtraction:", sub)


# 6. Default Function Behavior
def welcome(name="Guest"):
    print("Welcome", name)

welcome()
welcome("Abhishek")


# 7. Local Variable
def show():
    x = 100  # Local variable
    print("Local variable:", x)

show()


# 8. Global Variable
x = 50  # Global variable

def display():
    print("Global variable:", x)

display()


# 9. Modifying Global Variable
count = 0

def increase():
    global count
    count += 1

increase()
print("Updated count:", count)



