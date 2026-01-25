# creating a simple calculator
print("============================")
print("     Simple Calculator ")
print("============================")


def addition(x, y):
    return x + y


def subtraction(x, y):
    return x - y


def multiplication(x, y):
    return x * y


def division(x, y):
    if (y == 0):
        return "Error! division by zero."
    return x / y


# def calculator():
print("Enter the operation:")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("")


#  Take input from users
choice = input("Enter your choice (1/2/3/4): ")
print("")

# Validate choice
while True:
    if choice in ('1', '2', '3', '4'):
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if (choice == '1'):
            print(f"{num1} + {num2} =", addition(num1, num2))

        elif (choice == '2'):
            print(f"{num1} - {num2} =", subtraction(num1, num2))

        elif (choice == '3'):
            print(f"{num1} * {num2} =", multiplication(num1, num2))

        elif (choice == '4'):
            print(f"{num1} / {num2} =", division(num1, num2))

    else:
        print("Invalid choice! Please select a valid operation.")

        # Ask if user wants to continue
    again = input("Do you want to continue again?(y/n):").lower()
    if again != 'y':
        print("Thank you!, Goodbye.")
        print("")
        break
