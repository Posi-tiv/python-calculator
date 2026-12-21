choice = 0

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"

while choice != 5:
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    choice = int(input("Choose an operation (1-4, or 5 to exit): "))


    if choice == 5:
        print("Goodbye!")
    elif choice in (1, 2, 3, 4):
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))

        if choice == 1:
            print("Result: " + str(add(num1, num2)))
        elif choice == 2:
            print("Result: " + str(subtract(num1, num2)))
        elif choice == 3:
            print("Result: " + str(multiply(num1, num2)))
        elif choice == 4:
            print("Result: " + str(divide(num1, num2)))
    else:
        print("Invalid choice")