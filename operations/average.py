from .binary_operation import BinaryOperation


class Average(BinaryOperation):
    symbol = "@"
    priority = 5

    def calculate(self, operands: list[float]) -> float:
        return (operands[0]+operands[1])/ 2
    