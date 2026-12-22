class CalculatorInputError(ValueError):
    """Base exception for invalid calculator input."""

    pass


class InvalidCharacterError(CalculatorInputError):
    """Raised when an unknown character appears in the expression."""

    pass


class InvalidNumberError(CalculatorInputError):
    """Raised when a number has an invalid format, such as 3.2.2."""

    pass


class InvalidExpressionError(CalculatorInputError):
    """Raised when the expression has invalid syntax."""

    pass
