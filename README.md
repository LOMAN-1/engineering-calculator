# Engineering Calculator

A command-line engineering calculator developed with Python as my final project for **CS50's Introduction to Programming with Python (CS50P)**.

## Video Demo

[Watch the project demonstration on YouTube](https://youtu.be/cZf3BQ_Vvjw)

## Description

Engineering Calculator is a command-line application written in Python. It provides a collection of mathematical operations and number system conversion tools in one program.

The main goal of this project is to create a calculator that can handle basic arithmetic, more advanced mathematical calculations, and common number system conversions used in computer science.

The program is organized into two main categories: **Basic Arithmetic** and **Programmer's Tools**. Users first select a category and then choose an operation from its menu. Each operation is implemented in its own Python function, which makes the code easier to understand, maintain, and test.

## Features

### 1. Basic Arithmetic

This category contains 12 mathematical operations.

#### Addition
Adds two or more numbers. Users enter numbers in an expression format using the `+` operator.

Example: `10+20+30`

#### Subtraction
Subtracts numbers from the first number in the expression. Users separate the numbers with the `-` operator.

Example: `20-5-3`

#### Multiplication
Multiplies two or more numbers using the `*` operator.

Example: `2*3*4`

#### Division
Divides the first number by the following numbers, one after another, using the `/` operator.

Example: `100/2/5`

The function checks for division by zero and displays an error if a divisor is zero.

#### Integer Division
Performs integer division using the `//` operator. It returns the integer result of each division step.

Example: `20//3//2`

Division by zero is also checked.

#### Modulo
Calculates the remainder of division using the `%` operator.

Example: `20%6`

The function also handles division by zero.

#### Exponentiation
Raises a base number to a specified power using the `**` operator.

Example: `2**3`

#### Square Root
Calculates the square root of a number using Python's `math.sqrt()` function. Negative inputs are rejected.

#### Factorial
Calculates the factorial of a non-negative integer. The calculation is implemented using a loop. Negative numbers and decimal values are rejected.

Example: `5! = 120`

#### Absolute Value
Returns the absolute value of a number. Negative numbers become positive, while positive numbers and zero remain unchanged.

#### Percentage
Calculates a specified percentage of a given number.

For example, 20 percent of 150 is 30.

The program asks for the percentage and the original number separately.

#### Rounding
Rounds a number to a specified number of decimal places using Python's built-in `round()` function. Negative decimal-place inputs are rejected.

### 2. Programmer's Tools

This category provides four number system conversion operations.

#### Binary Conversion
Converts a non-negative decimal integer into binary (base 2). The conversion is implemented manually using repeated division by 2 and collecting the remainders.

Example: `10` → `1010`

#### Decimal Conversion
Converts a binary number into its decimal (base 10) equivalent. The program validates the input and calculates the decimal value using positional powers of 2.

Example: `1010` → `10`

#### Octal Conversion
Converts a non-negative decimal integer into octal (base 8). The conversion uses repeated division by 8 and collects the remainders.

Example: `64` → `100`

#### Hexadecimal Conversion
Converts a non-negative decimal integer into hexadecimal (base 16). The algorithm uses repeated division by 16 and a character set containing the digits `0-9` and letters `A-F`.

Example: `255` → `FF`

**Note:** Binary, octal, and hexadecimal conversion currently support non-negative decimal integers. Decimal conversion accepts binary input containing only `0` and `1`.

## Implementation

The application uses separate functions for each operation. The `main()` function controls the menus and directs users to the selected operation.

Most mathematical operations use Python's `float()` function to process numerical inputs. Number system conversions use integer inputs.

The project uses the following Python features and techniques:

- Functions to organize individual operations.
- `input()` and `print()` for command-line interaction.
- Loops for repeated calculations and number conversions.
- Conditional statements for checking input conditions and handling errors.
- String methods such as `split()` and `reversed()`.
- The `math` module for square root calculations.
- The built-in `round()` function for rounding numbers.

Each operation prints its result and also returns it. Returning values makes the functions easier to test independently.

## Error Handling

The program includes checks for several invalid mathematical inputs and calculation errors, including:

- Division by zero.
- Integer division by zero.
- Modulo by zero.
- Square roots of negative numbers.
- Factorials of negative numbers or non-integer values.
- Negative decimal places in rounding.
- Negative inputs for binary, octal, and hexadecimal conversions.
- Invalid binary digits and empty binary input.
- Invalid category and operation numbers in the menus.

## Testing

The project includes **46 automated tests** written with `pytest`.

The tests cover mathematical operations, number conversions, special cases such as zero, invalid inputs, division by zero, and the menu selection logic.

The `monkeypatch` fixture is used to simulate user input without manually entering values. The `capsys` fixture is used to check printed error messages.

All 46 tests passed successfully.

To run the tests:

```bash
pytest -v
```

## Technologies

- Python 3
- Math (Python standard library)
- Pytest

## Project Structure

```text
engineering-calculator/
│
├── project.py
├── test_project.py
└── README.md
```

- `project.py`: Contains the main program, menus, and all calculator functions.
- `test_project.py`: Contains automated tests for the calculator.
- `README.md`: Provides project information, features, and instructions.

## How to Run

Make sure Python is installed on your computer.

Open a terminal in the project directory and run:

```bash
python project.py
```

The main menu will appear, allowing you to choose between Basic Arithmetic and Programmer's Tools.

To run the automated tests, use:

```bash
pytest -v
```

## Author

Created by **Mehrsam Ali Mohammadian** as the final project for CS50's Introduction to Programming with Python (CS50P), 2026.
