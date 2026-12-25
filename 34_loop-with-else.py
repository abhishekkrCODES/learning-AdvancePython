
# ==========================================
#       PYTHON FOR LOOP WITH ELSE
# ==========================================

'''
In Python, else with a for loop executes only when the loop finishes normally, without break.

One-line trick for exams:
- break = Stop loop → No else.
- continue = Skip iteration → else executes.
- Normal completion = else executes.
'''

# 1. Basic For Loop with Else

for i in range(5):
    print(i)
else:
    print("Loop completed!") # all executed


# 2. For Loop with Else (List)

fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)
else:
    print("All fruits printed!") # all executed


# 3. For Loop with Else and If Condition

for i in range(1, 6):
    if i == 3:
        print("Number found:", i) 
else:
    print("Loop completed!")# all executed


# 4. For Loop with Else and Break

for i in range(1, 6):
    if i == 3:
        print("Break encountered!")
        break
    print(i)
else:
    print("Loop completed!")

# Else will NOT execute because break stopped the loop.


# 5. For Loop with Else and Continue

for i in range(1, 6):
    if i == 3:
        continue
    print(i)
else:
    print("Loop completed!")

# Else executes because continue does not terminate the loop.

print()
# 6. Searching an Element in a List

numbers = [10, 20, 30, 40, 50]
search = 30

for num in numbers:
    if num == search:
        print("Element found!")
        break
else:
    print("Element not found!") # else not executed

print()
# 7. Searching an Element (Not Present)

numbers = [10, 20, 30, 40, 50]
search = 100

for num in numbers:
    if num == search:
        print("Element found!")
        break
else:
    print("Element not found!") # else executed

print()
# 8. Checking Prime Number Using For-Else

num = 7

if num < 2:
    print("Not a Prime Number")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")


# 9. Checking Even Number Using For-Else

numbers = [1, 3, 5, 7, 8]

for num in numbers:
    if num % 2 == 0:
        print("Even number found:", num)
        break
else:
    print("No even number found!")


# 10. For Loop with Else and User Input

search = int(input("Enter number to search: "))
numbers = [10, 20, 30, 40, 50]

for num in numbers:
    if num == search:
        print("Number found!")
        break
else:
    print("Number not found!")


# ==========================================
#          END OF FOR-ELSE
# ==========================================
