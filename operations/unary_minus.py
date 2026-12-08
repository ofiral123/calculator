from .unary_operation import UnaryOperation
from .position import Position


class UnaryMinus(UnaryOperation):
    symbol = "-"
    # Lower priority than power but higher than addition and subtraction
    priority = 2
    position = Position.PREFIX

    def calculate(self, operands: list[float]) -> float:
        return -operands[0]