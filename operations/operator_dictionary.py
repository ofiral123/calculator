from .operators import *
from .math_operation import MathOperation
from .exceptions import InvalidCharacterError

class OperatorDictionary:
    """Stores operators and provides access to them by their keys."""
    __operators = {
        Addition.symbol: Addition(),
        Multiplication.symbol: Multiplication(),
        Division.symbol: Division(),
        Power.symbol: Power(),
        Modulo.symbol: Modulo(),
        Maximum.symbol: Maximum(),
        Minimum.symbol: Minimum(),
        Average.symbol: Average(),
        Negation.symbol: Negation(),
        Factorial.symbol: Factorial(),
        DigitSum.symbol: DigitSum(),
        # Different keys are used to distinguish between the three types of minus.
        "unary_minus": UnaryMinus(),
        "sign_minus": SignMinus(),
        "subtract_minus": Subtraction()
    }


    @classmethod
    def get_operator(cls, key: str) -> MathOperation:
        """
            Return the operator matching the given key.
            Raise InvalidCharacterError if the key is unknown.
            """
        if key not in cls.__operators:
            raise InvalidCharacterError(f"Unknown character: {key}")
        return cls.__operators[key]
