# 🧮 Interactive Calculator & Unit Converter

## Project Overview

The Interactive Calculator & Unit Converter is a simple Python-based, menu-driven application.
It allows users to perform basic arithmetic operations and convert different measurement units
through an interactive command-line interface.

The project demonstrates fundamental Python concepts through a practical application.

## Project Objectives

- Perform basic arithmetic calculations.
- Convert commonly used measurement units.
- Accept and validate user input.
- Handle invalid inputs and calculation errors.
- Practice Python functions, loops, conditions and dictionaries.

## Features

### 1. Arithmetic Calculator

The calculator supports the following operations:

- **Addition:** Adds two numbers.
- **Subtraction:** Finds the difference between two numbers.
- **Multiplication:** Multiplies two numbers.
- **Division:** Divides the first number by the second number.
- **Division by zero handling:** Displays an error instead of performing an invalid division.

### 2. Unit Converter

The application supports three unit conversions:

| Conversion | Formula |
|---|---|
| Kilometers to Miles | KM × 0.621371 |
| Celsius to Fahrenheit | (C × 9/5) + 32 |
| Kilograms to Pounds | KG × 2.20462 |

### 3. Input Validation

- Checks for empty numeric input.
- Accepts valid numerical values.
- Handles invalid numeric input using `try-except`.
- Displays an error message for invalid menu choices.
- Allows the user to try again after entering invalid input.

### 4. Menu-Driven Interface

- Displays the available calculator operations.
- Provides a separate menu for unit conversions.
- Allows users to perform multiple operations in one session.
- Allows users to return to the main menu.
- Provides an option to quit the application.

## Technologies Used

- **Programming Language:** Python 3.14.6
- **Code Editor:** Visual Studio Code
- **Application Type:** Command-Line Interface (CLI)

## Python Concepts Used

- Functions
- `while` loops
- Conditional statements (`if`, `elif` and `else`)
- Dictionaries
- User input and output
- Exception handling (`try-except`)
- Mathematical operations
- Formatted strings (f-strings)

## Project Structure

```text
Interactive-Calculator-Unit-Converter/
|
|-- calculator.py
|-- README.md
|-- calculator.png/
    |-- Project screenshots
```

## How to Run the Project

1. Install Python 3.10 or above.
2. Download or clone this repository.
3. Open the project folder in Visual Studio Code.
4. Open the integrated terminal.
5. Run the following command:

```bash
python calculator.py
```

6. Choose an operation from the menu.
7. Enter the requested numbers and view the result.

## Sample Output

### Arithmetic Calculation

```text
Welcome to the Calculator & Unit Converter!

===================================
       CALCULATOR & CONVERTER
===================================
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Unit Conversion
6. Quit

Enter your choice (1-6): 1
Enter first number: 25
Enter second number: 15
Result: 40
```

### Unit Conversion

```text
-------- UNIT CONVERSION --------
1. Kilometers to Miles
2. Celsius to Fahrenheit
3. Kilograms to Pounds
4. Back to Main Menu

Choose conversion (1-4): 1
Enter distance in KM: 10
Result: 6.21 miles
```

## Testing

The following test cases can be used to check the application:

| Test Case | Expected Result |
|---|---|
| 10 + 20 | 30 |
| 30 - 10 | 20 |
| 5 × 4 | 20 |
| 20 / 5 | 4 |
| Division by zero | Error message |
| 10 KM to Miles | 6.21 miles |
| 0°C to Fahrenheit | 32°F |
| 10 KG to Pounds | 22.05 pounds |
| Invalid numeric input | Error message |
| Empty numeric input | Error message |

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing a menu-driven Python application.
- Creating reusable functions for different operations.
- Using loops and conditional statements to control program flow.
- Storing conversion factors in a dictionary.
- Handling invalid inputs with exception handling.
- Applying mathematical formulas for unit conversion.
- Testing program behaviour with different inputs.

## Future Improvements

- Add more arithmetic operations.
- Include additional unit conversions.
- Add currency conversion.
- Develop a graphical user interface.
- Add a calculation history feature.

## Conclusion

This project provided hands-on experience with basic Python programming.
It helped me practise functions, loops, conditional statements, dictionaries and exception handling
while building a useful calculator and unit conversion application.

---

**Developed as part of the InternCircle Python Programming Internship.**
