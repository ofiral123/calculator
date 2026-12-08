from .position import Position
from .unary_operation import UnaryOperation


class Negation(UnaryOperation):
    symbol = "~"
    priority = 6
    position = Position.PREFIX

    def calculate(self, operands: list[float]) -> float:
        return -operands[0]