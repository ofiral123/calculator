from .position import Position
from .unary_operation import UnaryOperation


class Factorial(UnaryOperation):
    symbol = "!"
    priority = 6
    position = Position.POSTFIX

    def calculate(self, operands: list[float]) -> float:
        # Factorial is only defined for non negative integers
        if operands[0] % 1 != 0 or operands[0] < 0:
            raise ValueError("Factorial requires a non negative integer")
        result = 1
        for i in range(1,int(operands[0]) + 1):
            result *= i

        return float(result)