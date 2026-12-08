from .binary_operation import BinaryOperation


class Maximum(BinaryOperation):
    symbol = "$"
    priority = 5

    def calculate(self, operands: list[float]) -> float:
        if operands[0] > operands[1]:
            return operands[0]
        return operands[1]