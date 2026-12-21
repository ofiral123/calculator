from .math_operation import BinaryOperation, UnaryOperation
from .position import Position


class Addition(BinaryOperation):
    symbol = "+"
    priority = 1

    def calculate(self,operands: list[float]) -> float:
        return operands[0]+operands[1]

class Subtraction(BinaryOperation):
    symbol = "-"
    priority = 1

    def calculate(self, operands: list[float]) -> float:
        return operands[0] - operands[1]


class Division(BinaryOperation):

    symbol = "/"
    priority = 2


    def calculate(self, operands: list[float]) -> float:
        return operands[0] / operands[1]


class Multiplication(BinaryOperation):
    symbol = '*'
    priority = 2
    def calculate(self, operands: list[float]) -> float:
        return operands[0] * operands[1]


class Power(BinaryOperation):
    symbol = "^"
    priority = 3

    def calculate(self, operands: list[float]) -> float:
        # Checks if the result would be complex
        if operands[0] < 0 and operands[1] % 1 != 0:
            raise ValueError("Power result must be a real number")

        return pow(operands[0], operands[1])


class Modulo(BinaryOperation):
    symbol = "%"
    priority = 4

    def calculate(self, operands: list[float]) -> float:
        return operands[0] % operands[1]


class Minimum(BinaryOperation):
    symbol = "&"
    priority = 5

    def calculate(self, operands: list[float]) -> float:
        if operands[0] < operands[1]:
            return operands[0]
        return operands[1]


class Maximum(BinaryOperation):
    symbol = "$"
    priority = 5

    def calculate(self, operands: list[float]) -> float:
        if operands[0] > operands[1]:
            return operands[0]
        return operands[1]


class Average(BinaryOperation):
    symbol = "@"
    priority = 5

    def calculate(self, operands: list[float]) -> float:
        result = operands[0] + operands[1]

        if result == float("inf") or result == float("-inf"):
            return operands[0] / 2 + operands[1] / 2

        return result / 2


class Negation(UnaryOperation):
    symbol = "~"
    priority = 6
    position = Position.PREFIX

    def calculate(self, operands: list[float]) -> float:
        return -operands[0]


class Factorial(UnaryOperation):
    symbol = "!"
    priority = 6
    position = Position.POSTFIX

    def calculate(self, operands: list[float]) -> float:
        # Factorial is only defined for non negative integers
        if operands[0] % 1 != 0 or operands[0] < 0:
            raise ValueError("Factorial requires a non negative integer")
        elif operands[0]>170:
            raise OverflowError
        result = 1
        for i in range(1,int(operands[0]) + 1):
            result *= i

        return float(result)


class SignMinus(UnaryOperation):
    symbol = "-"
    priority = 7
    position = Position.PREFIX

    def calculate(self, operands: list[float]) -> float:
        return -operands[0]


class UnaryMinus(UnaryOperation):
    symbol = "-"
    # Lower priority than power but higher than addition and subtraction
    priority = 2
    position = Position.PREFIX

    def calculate(self, operands: list[float]) -> float:
        return -operands[0]