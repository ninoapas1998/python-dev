import art
print(art.logo)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    should_acc = True

    num1 = float(input("Enter first number: "))
    while should_acc:
        for symb in operations:
            print(symb)
        while True:
            op = input("Input operation: ")
            if op in operations:
                num2 = float(input("Enter second number: "))

                result = operations[op](num1, num2)
                print(f"{num1} {op} {num2} = {result}")

                choice = input(f"Type 'y' to continue calculation with {result} or type 'n' to start a new calculation: ")

                if choice == "y":
                    num1 = result
                else:
                    oper = False
                    print("\n" * 20)
            else:
                print("Wrong input. Try again.")

calculator()

# IF NON NUMBERS

# result = add()
#
# if operations[] == "+":
#     print(result)
# elif operations[input("Input operation: ")] == "-":
#     print(result)
# elif operations[input("Input operation: ")] == "*":
#     print(result)
# elif operations[input("Input operation: ")] == "/":
#     print(result)
