from .expression_solver import ExpressionSolver
from .expression_analyzer import ExpressionAnalyzer
from .expression_validator import ExpressionValidator
from .exceptions import CalculatorInputError


class CalculationProcess:
    @staticmethod
    def _calculation_process(expression: str) -> float:
        expression_list = ExpressionAnalyzer.analyze(expression)
        ExpressionValidator.validate(expression_list)
        return ExpressionSolver.solve(expression_list)
    