class CalculatorInputError(ValueError):
    pass

class InvalidCharacterError(CalculatorInputError):
    pass

class InvalidNumberError(CalculatorInputError):
    pass

class InvalidExpressionError(CalculatorInputError):
    pass

