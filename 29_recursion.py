
# ==========================================
#         PYTHON RECURSION - ONE VIEW
# ==========================================

# 1. Basic Recursion
# A function calling itself is called recursion.

def greet():
    print("Hello Python!")

    # Function calls itself
    # Base condition prevents infinite recursion
    return

greet()


def factorial(n):
    if(n==0 or n==1):
        return 1
    else: 
        return n*factorial(n-1)  

print(factorial(4))
