# Interactive Calculator & Unit Converter

def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        raise ZeroDivisionError
    return a / b


def km_to_miles(km):
    return km * 0.621371


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * 2.20462


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def return_or_exit():
    while True:
        print("\nWhat would you like to do next?")
        print("1. Return to Main Menu")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            return True
        elif choice == "2":
            print("\nThank you for using the Calculator!")
            return False
        else:
            print("Invalid choice! Please enter 1 or 2.")


def main():
    print("====================================")
    print("   INTERACTIVE CALCULATOR")
    print("====================================")
    print("Welcome to my Python Calculator!")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4"]:
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")

            if choice == "1":
                result = addition(a, b)
                print(f"\nResult: {a} + {b} = {result}")

            elif choice == "2":
                result = subtraction(a, b)
                print(f"\nResult: {a} - {b} = {result}")

            elif choice == "3":
                result = multiplication(a, b)
                print(f"\nResult: {a} * {b} = {result}")

            elif choice == "4":
                try:
                    result = division(a, b)
                    print(f"\nResult: {a} / {b} = {result}")
                except ZeroDivisionError:
                    print("\nError: Cannot divide by zero!")

            if not return_or_exit():
                break

        elif choice == "5":
            print("\n======= UNIT CONVERTER =======")
            print("1. KM to Miles")
            print("2. Celsius to Fahrenheit")
            print("3. KG to Pounds")

            conversion = input("Enter your choice: ")

            if conversion == "1":
                value = get_number("Enter kilometers: ")
                result = km_to_miles(value)
                print(f"\n{value} KM = {result:.4f} Miles")

            elif conversion == "2":
                value = get_number("Enter Celsius: ")
                result = celsius_to_fahrenheit(value)
                print(f"\n{value} Celsius = {result:.2f} Fahrenheit")

            elif conversion == "3":
                value = get_number("Enter kilograms: ")
                result = kg_to_pounds(value)
                print(f"\n{value} KG = {result:.4f} Pounds")

            else:
                print("\nInvalid conversion choice!")

            if not return_or_exit():
                break

        elif choice == "6":
            print("\nThank you for using the Calculator!")
            break

        else:
            print("\nInvalid choice! Please select a valid option.")


if __name__ == "__main__":
    main()