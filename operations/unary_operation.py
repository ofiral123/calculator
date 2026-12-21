from .math_operation import MathOperation
from abc import ABC


class UnaryOperation(MathOperation,ABC):
    num_of_operands=1
    