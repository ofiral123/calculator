from docutils.utils.math.math2html import Position
from .position import Position
from .math_operation import MathOperation


class BinaryOperation(MathOperation):
    position = Position.INFIX
    num_of_operands = 2