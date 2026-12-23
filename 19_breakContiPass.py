# ==========================================
# 1. BREAK STATEMENT
# ==========================================

print("\nBREAK STATEMENT")

for i in range(1, 6):
    if i == 3:
        break

    print(i)

# Output: 1 2
# break terminates the entire loop.


# ==========================================
# 2. CONTINUE STATEMENT
# ==========================================

print("\nCONTINUE STATEMENT")

for i in range(1, 6):
    if i == 3:
        continue

    print(i)

# Output: 1 2 4 5
# continue skips the current iteration.


# ==========================================
# 3. PASS STATEMENT
# ==========================================

print("\nPASS STATEMENT")

for i in range(1, 6):
    if i == 3:
        pass

    print(i)

# pass does nothing.
# It acts as a placeholder.

