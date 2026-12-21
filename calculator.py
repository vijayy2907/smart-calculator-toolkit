
# ==========================================
# INTERN CIRCLE - TASK 1
# MENU-DRIVEN CALCULATOR & UNIT CONVERTER
# ==========================================

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to read valid numeric input
def read_number(prompt):
    while True:
        try:
            value = input(prompt).strip()

            if value == "":
                print("Input cannot be empty. Try again.")
                continue

            return float(value)

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Function to display the main menu
def display_menu():
    print("\n===================================")
    print("       CALCULATOR & CONVERTER")
    print("===================================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Unit Conversion")
    print("6. Quit")
    print("===================================")


# Function to display conversion menu
def conversion_menu():
    while True:
        print("\n-------- UNIT CONVERSION --------")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose conversion (1-4): ").strip()

        if choice == "4":
            break

        elif choice == "1":
            km = read_number("Enter distance in KM: ")
            print(f"Result: {km_to_miles(km):.2f} miles")

        elif choice == "2":
            celsius = read_number("Enter temperature in Celsius: ")
            print(
                f"Result: {celsius_to_fahrenheit(celsius):.2f} Fahrenheit"
            )

        elif choice == "3":
            kg = read_number("Enter weight in KG: ")
            print(f"Result: {kg_to_pounds(kg):.2f} pounds")

        else:
            print("Invalid choice! Select between 1 and 4.")


# Main program
def main():
    print("Welcome to the Calculator & Unit Converter!")

    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("\nThank you for using this program!")
            print("Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):
            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                result = add(num1, num2)

            elif choice == "2":
                result = subtract(num1, num2)

            elif choice == "3":
                result = multiply(num1, num2)

            else:
                result = divide(num1, num2)

            if result is None:
                print("Error: Cannot divide by zero.")
            else:
                print(f"Result: {result:g}")

        elif choice == "5":
            conversion_menu()

        else:
            print("Invalid choice! Please select between 1 and 6.")


# Program execution starts here
if __name__ == "__main__":
    main()
