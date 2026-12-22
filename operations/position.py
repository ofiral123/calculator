from enum import Enum


class Position(Enum):
    """Defines the position of an operator to its operands."""

    PREFIX = -1
    INFIX = 0
    POSTFIX = 1
