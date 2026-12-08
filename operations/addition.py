from .binary_operation import BinaryOperation

class Addition(BinaryOperation):
    symbol = "+"
    priority = 1

    def calculate(self,operands: list[float]) -> float:
        return operands[0]+operands[1]