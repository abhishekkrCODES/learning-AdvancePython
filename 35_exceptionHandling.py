#----------exception handling----------

"""
Exception Handling allows a program to handle unexpected errors during execution in a controlled way, instead of crashing abruptly. It enables programs to detect errors, manage them properly and continue execution wherever possible.

Handles runtime errors such as invalid input, file not found, division by zero and type mismatches that occur during program execution.

Helps improve program reliability by ensuring the application does not terminate unexpectedly when an error occurs.
"""

# write a table using input
try:
    num = int(input("Enter a number: "))
    for i in range (1,11):
        print(f"{num} X {i} = {num*i}")
    print()

except:
    print()
    print('''
    ---------------
    give valid input
    ---------------
        ''')
    print()

print("The question is ended !")
print()