from .binary_operation import BinaryOperation

class Multiplication(BinaryOperation):
    symbol = '*'
    priority = 2
    def calculate(self, operands: list[float]) -> float:
        return operands[0] * operands[1]