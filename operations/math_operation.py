from abc import ABC, abstractmethod
from .position import Position


"""Base class for all mathematical operations."""
class MathOperation(ABC):
    symbol: str
    num_of_operands: int
    priority: int
    position: Position

    @abstractmethod
    def calculate(self, operands: list[int | float]) -> int | float:
        """
        Calculate the result of the operation

        Receives a list of operands with exactly num_of_operands elements
        Returns the result of applying the operator to the operands
        """
        pass

    """Return the symbol of the operator."""
    def __str__(self) -> str:
        return self.symbol

"""Base class for operations with one operand."""
class UnaryOperation(MathOperation,ABC):
    num_of_operands=1

"""Base class for operations with two operands."""
class BinaryOperation(MathOperation,ABC):
    position = Position.INFIX
    num_of_operands = 2
