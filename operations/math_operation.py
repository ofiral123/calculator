from abc import ABC, abstractmethod
from .position import Position


class MathOperation(ABC):
    """Base class for all mathematical operations."""

    symbol: str
    num_of_operands: int
    priority: int | float
    position: Position

    @abstractmethod
    def calculate(self, operands: list[int | float]) -> int | float:
        """
        Calculate the result of the operation

        Receives a list of operands with exactly num_of_operands elements
        Returns the result of applying the operator to the operands
        """
        pass

    def __str__(self) -> str:
        """Return the symbol of the operator."""
        return self.symbol


class UnaryOperation(MathOperation, ABC):
    """Base class for operations with one operand."""

    num_of_operands = 1


class BinaryOperation(MathOperation, ABC):
    """Base class for operations with two operands."""

    position = Position.INFIX
    num_of_operands = 2
