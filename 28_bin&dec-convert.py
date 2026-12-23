
# Binary and Decimal Converter

print("1. Binary to Decimal")
print("2. Decimal to Binary")

choice = int(input("Enter your choice: "))

if choice == 1:

    binary = input("Enter binary number: ")
    decimal = int(binary, 2)

    print("Decimal:", decimal)

elif choice == 2:

    decimal = int(input("Enter decimal number: "))
    binary = bin(decimal)[2:]

    print("Binary:", binary)

else:
    print("Invalid Choice!")
