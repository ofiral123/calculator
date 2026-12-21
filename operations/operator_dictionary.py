from .operators import *
from .math_operation import MathOperation
from .exceptions import InvalidCharacterError

class OperatorDictionary:
    __operators = {
        "+":Addition(),
        "*": Multiplication(),
        "/": Division(),
        "^": Power(),
        "%": Modulo(),
        "$":Maximum(),
        "&":Minimum(),
        "@":Average(),
        "~":Negation(),
        "!":Factorial(),
        "unary_minus":UnaryMinus(),
        "sign_minus":SignMinus(),
        "subtract_minus":Subtraction()
    }


    @classmethod
    def get_operator(cls, key: str) -> MathOperation:
        if key not in cls.__operators:
            raise InvalidCharacterError(f"Unknown character: {key}")
        return cls.__operators[key]
