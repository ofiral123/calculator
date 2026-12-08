from .unary_operation import UnaryOperation
from .position import Position


class SignMinus(UnaryOperation):
    symbol = "-"
    priority = 7
    position = Position.PREFIX

    def calculate(self, operands: list[float]) -> float:
        return -operands[0]