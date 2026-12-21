from .position import Position
from .math_operation import MathOperation
from abc import ABC

class BinaryOperation(MathOperation,ABC):
    position = Position.INFIX
    num_of_operands = 2