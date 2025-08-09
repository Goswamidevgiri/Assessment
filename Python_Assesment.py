def addition(a,b):
    return a + b
def subtraction(a,b):
    return a - b
def multiplication(a,b):
    return a * b
def division(a,b):
    if b != 0:
        return a / b
    else:
        return "Division by zero is not allowed"

while True:
    s="Menu"
    print("***************Menu***************")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    
    choice = int(input("Enter your choice : "))
    
    if choice == 1:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("Result:", addition(a, b))
    elif choice == 2:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("Result:", subtraction(a, b))
    elif choice == 3:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("Result:", multiplication(a, b))
    elif choice == 4:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("Result:", division(a, b))
    elif choice == 5:
        print("Thank You .")
    else:
        print("Invalid choice, please try again.")