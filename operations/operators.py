from .math_operation import BinaryOperation, UnaryOperation
from .position import Position


class Addition(BinaryOperation):
    symbol = "+"
    priority = 1

    def calculate(self, operands: list[int | float]) -> int | float:
        return operands[0] + operands[1]


class Subtraction(BinaryOperation):
    symbol = "-"
    priority = 1

    def calculate(self, operands: list[int | float]) -> int | float:
        return operands[0] - operands[1]


class Division(BinaryOperation):
    symbol = "/"
    priority = 2

    def calculate(self, operands: list[int | float]) -> int | float:
        # Keep integer results int when the division has no remainder.
        if isinstance(operands[0], int) and isinstance(operands[1], int):
            if operands[0] % operands[1] == 0:
                return operands[0] // operands[1]

        return operands[0] / operands[1]


class Multiplication(BinaryOperation):
    symbol = "*"
    priority = 2

    def calculate(self, operands: list[int | float]) -> int | float:
        return operands[0] * operands[1]


class Power(BinaryOperation):
    symbol = "^"
    priority = 3

    def calculate(self, operands: list[int | float]) -> int | float:
        # Checks if the result would be complex
        if operands[0] < 0 and operands[1] % 1 != 0:
            raise ValueError("Power result must be a real number")

        # Prevent calculations of extremely large powers.
        if abs(operands[0]) >= 2 and operands[1] >= 1024:
            raise OverflowError

        return pow(operands[0], operands[1])


class Modulo(BinaryOperation):
    symbol = "%"
    priority = 4

    def calculate(self, operands: list[int | float]) -> int | float:
        return operands[0] % operands[1]


class Minimum(BinaryOperation):
    symbol = "&"
    priority = 5

    def calculate(self, operands: list[int | float]) -> int | float:
        if operands[0] < operands[1]:
            return operands[0]
        return operands[1]


class Maximum(BinaryOperation):
    symbol = "$"
    priority = 5

    def calculate(self, operands: list[int | float]) -> int | float:
        if operands[0] > operands[1]:
            return operands[0]
        return operands[1]


class Average(BinaryOperation):
    symbol = "@"
    priority = 5

    def calculate(self, operands: list[int | float]) -> int | float:
        result = operands[0] + operands[1]

        # Preserve integer precision when possible.
        if isinstance(result, int) and result % 2 == 0:
            return result // 2
        # Divide before adding to prevent overflow.
        if abs(result) == float("inf"):
            return operands[0] / 2 + operands[1] / 2

        return result / 2


class Negation(UnaryOperation):
    symbol = "~"
    priority = 6
    position = Position.PREFIX

    def calculate(self, operands: list[int | float]) -> int | float:
        return -operands[0]


class Factorial(UnaryOperation):
    symbol = "!"
    priority = 6
    position = Position.POSTFIX

    def calculate(self, operands: list[int | float]) -> int | float:
        # Factorial is only defined for non negative integers
        if operands[0] % 1 != 0 or operands[0] < 0:
            raise ValueError("Factorial requires a non negative integer")
        # 170 is the largest factorial input within the float range.
        elif operands[0] > 170:
            raise OverflowError
        result = 1
        for i in range(1, int(operands[0]) + 1):
            result *= i

        return result


class SignMinus(UnaryOperation):
    symbol = "-"
    # Higher priority than power.
    priority = 7
    position = Position.PREFIX

    def calculate(self, operands: list[int | float]) -> int | float:
        return -operands[0]


class UnaryMinus(UnaryOperation):
    symbol = "-"
    # Lower priority than power but higher than addition and subtraction
    priority = 2.5
    position = Position.PREFIX

    def calculate(self, operands: list[int | float]) -> int | float:
        return -operands[0]


class DigitSum(UnaryOperation):
    symbol = "#"
    priority = 6
    position = Position.POSTFIX

    def calculate(self, operands: list[int | float]) -> int | float:
        if operands[0] <= 0:
            raise ValueError("Digit sum requires a positive number")

        result = 0

        for digit in str(operands[0]):
            # Ignore the exponent in scientific notation.
            if digit == "e":
                break
            if digit != ".":
                result += int(digit)

        return result
