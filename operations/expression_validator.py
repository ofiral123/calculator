from .position import Position
from .math_operation import MathOperation
from .operators import UnaryMinus, SignMinus, Negation
from .exceptions import InvalidExpressionError


class ExpressionValidator:
    """Validates the syntax of mathematical expressions."""

    # Defines which element types can appear after each element type.
    __allowed_next = {
        "NUMBER": {"INFIX", "POSTFIX", "CLOSE_PARENTHESIS"},
        "INFIX": {"NUMBER", "SIGN_MINUS", "NEGATION", "OPEN_PARENTHESIS"},
        "POSTFIX": {"INFIX", "POSTFIX", "CLOSE_PARENTHESIS"},
        "UNARY_MINUS": {"NUMBER", "UNARY_MINUS", "OPEN_PARENTHESIS"},
        "SIGN_MINUS": {"NUMBER", "SIGN_MINUS", "OPEN_PARENTHESIS"},
        "NEGATION": {"NUMBER", "SIGN_MINUS", "OPEN_PARENTHESIS"},
        "OPEN_PARENTHESIS": {
            "NUMBER",
            "UNARY_MINUS",
            "NEGATION",
            "OPEN_PARENTHESIS",
        },
        "CLOSE_PARENTHESIS": {"INFIX", "POSTFIX", "CLOSE_PARENTHESIS"},
    }

    @staticmethod
    def _get_key(item: float | int | MathOperation | str) -> str:
        """Return the element type used for validation."""
        if isinstance(item, (int, float)):
            return "NUMBER"
        elif item == "(":
            return "OPEN_PARENTHESIS"
        elif item == ")":
            return "CLOSE_PARENTHESIS"
        elif isinstance(item, UnaryMinus):
            return "UNARY_MINUS"
        elif isinstance(item, SignMinus):
            return "SIGN_MINUS"
        elif isinstance(item, Negation):
            return "NEGATION"
        elif (
            isinstance(item, MathOperation) and item.position == Position.INFIX
        ):
            return "INFIX"
        elif (
            isinstance(item, MathOperation)
            and item.position == Position.POSTFIX
        ):
            return "POSTFIX"
        raise RuntimeError("Unknown item type")

    @staticmethod
    def _validate_boundaries(expression_list):
        """Check that the expression is not empty and has valid first and last elements."""
        if not expression_list:
            raise InvalidExpressionError("Empty expression")
        first_item = ExpressionValidator._get_key(expression_list[0])
        last_item = ExpressionValidator._get_key(expression_list[-1])
        if (
            first_item != "NUMBER"
            and first_item != "OPEN_PARENTHESIS"
            and not (
                isinstance(expression_list[0], MathOperation)
                and expression_list[0].position == Position.PREFIX
            )
        ):
            raise InvalidExpressionError(
                f"Expression cannot start with {expression_list[0]}"
            )
        if (
            last_item != "NUMBER"
            and last_item != "CLOSE_PARENTHESIS"
            and last_item != "POSTFIX"
        ):
            raise InvalidExpressionError(
                f"Expression cannot end with {expression_list[-1]}"
            )

    @staticmethod
    def _validate_parentheses(expression_list):
        """Check that parentheses are balanced and correctly ordered."""
        counter = 0
        for item in expression_list:
            if item == "(":
                counter += 1
            elif item == ")":
                counter -= 1
            if counter < 0:
                raise InvalidExpressionError("Invalid parentheses")
        if counter != 0:
            raise InvalidExpressionError("Invalid parentheses")

    @classmethod
    def _validate_order(cls, expression_list):
        """Check that each element can legally appear after the previous one."""
        for i in range(len(expression_list) - 1):
            item = cls._get_key(expression_list[i])
            next_item = cls._get_key(expression_list[i + 1])
            if next_item not in cls.__allowed_next[item]:
                raise InvalidExpressionError(
                    f"{expression_list[i + 1]} cannot appear after {expression_list[i]}"
                )

    @classmethod
    def validate(cls, expression_list):
        """Perform all syntax validation checks on the expression."""
        cls._validate_boundaries(expression_list)
        cls._validate_parentheses(expression_list)
        cls._validate_order(expression_list)
