

def main():
    print("1. Basic Arithmetic  ")
    print("2. Programmer's Tools  ")

    opration_number1 = int(input("Enter the operation number: "))

    if opration_number1 == 1:
        print("1.Addition ")
        print("2.Subtraction ")
        print("3.Multiplication ")
        print("4.Division ")
        print("5.Integer Division ")
        print("6.Modulo ")
        print("7.Exponentiation ")
        print("8.Square Root ")
        print("9.Factorial ")
        print("10.Absolute Value ")
        print("11.Percentage ")
        print("12.Rounding ")

        opration_number2 = int(input("Enter the operation number: "))
        if opration_number2 == 1:
            addition()

        elif opration_number2 == 2:
            subtraction()

        elif opration_number2 == 3:
            multiplication()

        elif opration_number2 == 4:
            division()

        elif opration_number2 == 5:
            integer_division()

        elif opration_number2 == 6:
            modulo( )

        elif opration_number2 == 7:
            exponentiation()

        elif opration_number2 == 8:
            square_root()

        elif opration_number2 == 9:
            factorial()

        elif opration_number2 == 10:
            absolute_value()

        elif opration_number2 == 11:
            percentage_of_number()

        elif opration_number2 == 12:
            rounding()
        else:
            print("Invalid operation number") 

    elif opration_number1 == 2:
        print("Binary Conversion ")
        print("Decimal Conversion ")
        print("Octal Conversion ")
        print("Hexadecimal Conversion ")

        opration_number3 = int(input("Enter the operation number: "))
        if opration_number3 == 1:
            binary_conversion()

        elif opration_number3 == 2:
            decimal_conversion()

        elif opration_number3 == 3:
            octal_conversion()

        elif opration_number3 == 4:
            hexadecimal_conversion()

        else:
            print("Invalid operation number")

    else:
        print("Invalid operation number")


def addition():
    numbers = input("Enter numbers to [x+y+...] format: ").split("+")

    result = 0

    for number in numbers:
        result += float(number)

    print(result)
    return result


def subtraction():
    numbers = input("Enter numbers to [x-y-...] format: ").split("-")

    result = float(numbers[0])

    for number in numbers[1:]:
        result -= float(number)

    print(result)
    return result


def multiplication():
    numbers = input("Enter expression: ")

    numbers = numbers.split("*")

    result = 1

    for number in numbers:
        result *= float(number)

    print(result)
    return result


def division():
    numbers = input("Enter expression: ")

    numbers = numbers.split("/")

    result = float(numbers[0])

    for number in numbers[1:]:
        divisor = float(number)

        if divisor == 0:
            print("Error: Division by zero")
            return

        result /= divisor

    print(result)
    return result


def integer_division():
    numbers = input("Enter expression: ")

    numbers = numbers.split("//")

    result = float(numbers[0])

    for number in numbers[1:]:
        divisor = float(number)

        if divisor == 0:
            print("Error: Division by zero")
            return

        result //= divisor

    print(result)
    return result

def modulo():
    numbers = input("Enter expression: ")

    numbers = numbers.split("%")

    result = float(numbers[0])

    for number in numbers[1:]:
        divisor = float(number)

        if divisor == 0:
            print("Error: Division by zero")
            return

        result %= divisor

    print(result)
    return result 


def exponentiation():
    numbers = input("Enter expression: ")

    numbers = numbers.split("**")

    base = float(numbers[0])
    exponent = float(numbers[1])

    result = base ** exponent

    print(result)
    return result


import math


def square_root():
    number = float(input("Enter a number: "))

    if number < 0:
        print("Error: Cannot calculate square root of a negative number")
        return

    result = math.sqrt(number)

    print(result)
    return result

def factorial():
    number = float(input("Enter a number: "))

    if number < 0 or not number.is_integer():
        print("Error: Factorial is only defined for non-negative integers")
        return

    number = int(number)

    result = 1

    for i in range(1, number + 1):
        result *= i

    print(result)
    return result

def absolute_value():
    number = float(input("Enter a number: "))

    if number < 0:
        result = -number
    else:
        result = number

    print(result)
    return result

def percentage_of_number():
    percentage = float(input("Enter percentage: "))
    number = float(input("Enter number: "))

    result = (percentage / 100) * number

    print(result)
    return result

def rounding():
    number = float(input("Enter a number: "))
    digits = int(input("Enter decimal places: "))

    if digits < 0:
        print("Error: Decimal places cannot be negative")
        return

    result = round(number, digits)

    print(result)
    return result   

def binary_conversion():
    number = int(input("Enter a decimal number: "))

    if number < 0:
        print("Error: Only non-negative integers are supported")
        return

    if number == 0:
        result = "0"
    else:
        result = ""

        while number > 0:
            remainder = number % 2
            result = str(remainder) + result
            number //= 2

    print(result)
    return result

def decimal_conversion():
    binary = input("Enter a binary number: ")

    if not binary or any(digit not in "01" for digit in binary):
        print("Error: Invalid binary number")
        return

    result = 0
    power = 0

    for digit in reversed(binary):
        result += int(digit) * (2 ** power)
        power += 1

    print(result)
    return result

def octal_conversion():
    number = int(input("Enter a decimal number: "))

    if number < 0:
        print("Error: Only non-negative integers are supported")
        return

    if number == 0:
        result = "0"
    else:
        result = ""

        while number > 0:
            remainder = number % 8
            result = str(remainder) + result
            number //= 8

    print(result)
    return result

def hexadecimal_conversion():
    number = int(input("Enter a decimal number: "))

    if number < 0:
        print("Error: Only non-negative integers are supported")
        return

    digits = "0123456789ABCDEF"

    if number == 0:
        result = "0"
    else:
        result = ""

        while number > 0:
            remainder = number % 16
            result = digits[remainder] + result
            number //= 16

    print(result)
    return result




if __name__ == "__main__":
    main()