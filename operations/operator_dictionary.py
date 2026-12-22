from .operators import *
from .math_operation import MathOperation
from .exceptions import InvalidCharacterError

class OperatorDictionary:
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
        "unary_minus": UnaryMinus(),
        "sign_minus": SignMinus(),
        "subtract_minus": Subtraction()
    }


    @classmethod
    def get_operator(cls, key: str) -> MathOperation:
        if key not in cls.__operators:
            raise InvalidCharacterError(f"Unknown character: {key}")
        return cls.__operators[key]
