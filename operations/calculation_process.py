from .expression_solver import ExpressionSolver
from .expression_analyzer import ExpressionAnalyzer
from .expression_validator import ExpressionValidator
from .exceptions import CalculatorInputError


class CalculationProcess:
    @staticmethod
    def _calculation_process(expression: str) -> int | float:
        expression_list = ExpressionAnalyzer.analyze(expression)
        ExpressionValidator.validate(expression_list)
        return ExpressionSolver.solve(expression_list)

    @staticmethod
    def calculate(expression: str) -> int | float | str:
        try:
            result = CalculationProcess._calculation_process(expression)

        except CalculatorInputError as error:
            return f"Syntax error: {error}"

        except ZeroDivisionError:
            return "Undefined calculation: Cannot divide by zero"

        except OverflowError:
            return "Calculation error: Result is too large"

        except ValueError as error:
            return f"Undefined calculation: {error}"

        except Exception as error:
            return f"Unexpected error: {error}"

        return result