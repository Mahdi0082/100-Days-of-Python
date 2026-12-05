

def add(n1,n2):
    return n1 + n2
def subtract(n1,n2):
    return n1 - n2
def multiply(n1,n2):
    return n1 * n2
def divide(n1,n2):
    return n1 / n2

def operators():
    print("+")
    print("-")
    print("*")
    print("/")

while True:
    n1 = float(input("Enter your first number: "))

    use_result = True
    while use_result:
        operators()
        opp = input("Enter your operator from above: ")
        while opp not in ['+', '-', '*', '/']:
            print("Wrong operator. Please try again.")
            opp = input("Enter your operator from above: ")

        n2 = float(input("Enter your second number: "))

        if opp == '+':
            result = add(n1, n2)
        elif opp == '-':
            result = subtract(n1, n2)
        elif opp == '*':
            result = multiply(n1, n2)
        else:
            result = divide(n1, n2)

        print(f"{n1} {opp} {n2} = {result}")

        choice = input(f"Type 'y' to continue with {result}, or 'n' to start a new calculation: ").lower()
        while choice != 'y' and choice != 'n':
            print("Wrong input. Please type 'y' or 'n'.")
            choice = input(f"Type 'y' to continue with {result}, or 'n' to start a new calculation: ").lower()

        if choice == 'y':
            n1 = result
        else:
            use_result = False
            print("\n" * 100)
