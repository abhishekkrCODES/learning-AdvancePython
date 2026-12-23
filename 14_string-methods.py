# ==========================================
# 10. COMMON STRING METHODS
# ==========================================

print("\nSTRING METHODS")

text = "hello python"

print(text.upper())       # HELLO PYTHON
print(text.lower())       # hello python
print(text.capitalize())  # Hello python
print(text.title())       # Hello Python
print(text.swapcase())    # HELLO PYTHON


# ==========================================
# 11. REMOVING SPACES
# ==========================================

print("\nREMOVING BY .strip()")
#syntax:  string.strip("characters")

#the .strip() method removes leading and trailing 
# characters (whitespace by default) from a string and #returns a new string.


text = "  Hello Python  "
text2= "&&&python$$$"

print(text.strip())    # Removes both-side spaces (Hello Python)
print(text2.lstrip("&"))  # python$$$
print(text2.rstrip("$"))  # &&&python

# ==========================================
# 12. FINDING AND REPLACING
# ==========================================

print("\nFIND AND REPLACE")

text = "I love Python"

print(text.find("Python"))       # 7
print(text.index("love"))        # 2
print(text.count("o"))           # 2

print(text.replace("Python", "AI"))
# I love AI

print(text.startswith("I"))      # True
print(text.endswith("Python"))   # True


# ==========================================
# 13. STRING SPLITTING AND JOINING
# ==========================================

print("\nSPLIT AND JOIN")

text = "Python is easy to learn"

words = text.split()

print(words)
# ['Python', 'is', 'easy', 'to', 'learn']

result = "-".join(words)

print(result)
# Python-is-easy-to-learn


# ==========================================
# 14. CHECKING STRING CONTENT
# ==========================================

print("\nSTRING CHECKING")

a = "Python"
b = "12345"
c = "Python123"
d = "hello123"
e = "HELLO"

print(a.isalpha())    # True (Only alphabets)
print(b.isdigit())    # True (Only digits)
print(c.isalnum())    # True (Alphanumeric)
print(d.islower())    # True (Lowercase)
print(e.isupper())    # True (Uppercase)

print(" ".isspace())  # True (Only whitespace)


# ==========================================
# 15. STRING FORMATTING
# ==========================================

print("\nSTRING FORMATTING")

name = "Abhishek"
age = 21

# Using f-string (Recommended)

print(f"My name is {name} and I am {age} years old.")

# ==========================================
# 16. Raw string
# ==========================================

print(r"C:\Users\Abhishek\Python")


# ==========================================
# 17. STRING MEMBERSHIP
# ==========================================

print("\nSTRING MEMBERSHIP")

text = "Python Programming"

print("Python" in text)       # True
print("Java" in text)         # False
print("Java" not in text)     # True
