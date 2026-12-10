from .addition import Addition
from .subtraction import Subtraction
from .division import Division
from .multiplication import Multiplication
from .power import Power
from .modulo import Modulo
from .maximum import Maximum
from .minimum import Minimum
from .average import Average
from .negation import Negation
from .factorial import Factorial
from .unary_minus import UnaryMinus
from .sign_minus import SignMinus
from .math_operation import MathOperation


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
            raise ValueError("Operator not found")
        return cls.__operators[key]
