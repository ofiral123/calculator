from .binary_operation import BinaryOperation


class Modulo(BinaryOperation):
    symbol = "%"
    priority = 4

    def calculate(self, operands: list[float]) -> float:
        return operands[0] % operands[1]