def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    else:
        return a / b
a = int(input("Enter the first number (A): "))
b = int(input("Enter the second number (B): "))

print("\nChoose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1/2/3/4): "))

if choice == 1:
    result = add(a, b)
    print(f"The result of addition is: {result}")
elif choice == 2:
    result = sub(a, b)
    print(f"The result of subtraction is: {result}")
elif choice == 3:
    result = mul(a, b)
    print(f"The result of multiplication is: {result}")
elif choice == 4:
    result = div(a, b)
    print(f"The result of division is: {result}")
else:
    print("Invalid choice. Please choose a number from 1 to 4.")lp