from .position import Position
from .math_operation import MathOperation
from .operators import UnaryMinus
from .operator_dictionary import OperatorDictionary
from .exceptions import InvalidNumberError


class ExpressionAnalyzer:
    """Converts mathematical expressions into a list of elements."""

    @staticmethod
    def analyze(expression: str) -> list[int | float | MathOperation | str]:
        """
        Receive a string and convert it into a list.
        Convert numbers to floats or int, keep parentheses as strings,
        and convert operators to their matching objects.
        Distinguish between the three types of minus.
        """
        expression = expression.replace(" ", "").replace("\t", "")
        expression_list = []
        i = 0

        while i < len(expression):
            save_num = []

            # Collect all characters that belong to the current number.
            while i < len(expression) and (
                expression[i] == "." or expression[i].isdigit()
            ):
                save_num.append(expression[i])
                i += 1
            if save_num:
                try:
                    number = "".join(save_num)
                    # Remove trailing decimal zeros to preserve integer precision.
                    if number.count(".") == 1 and number != ".":
                        number = number.rstrip("0").removesuffix(".")

                    # Handle numbers such as .0 and .00.
                    if number == "":
                        number = "0"

                    if "." in number:
                        result = float(number)
                    else:
                        result = int(number)

                    # Check that the number is within the supported range.
                    if abs(float(result)) == float("inf"):
                        raise OverflowError
                    expression_list.append(result)

                except ValueError:
                    raise InvalidNumberError(
                        f"Invalid number: {''.join(save_num)}"
                    )
                continue
            if expression[i] == "(" or expression[i] == ")":
                expression_list.append(expression[i])
                i += 1
                continue
            else:
                if expression[i] == "-":
                    expression_list.append(
                        OperatorDictionary.get_operator(
                            ExpressionAnalyzer._identify_minus(expression_list)
                        )
                    )
                else:
                    expression_list.append(
                        OperatorDictionary.get_operator(expression[i])
                    )
                i += 1

        return expression_list

    @staticmethod
    def _identify_minus(
        expression_list: list[int | float | MathOperation | str],
    ) -> str:
        """
        Identify the minus type based on the previous element
        and return its matching dictionary key.
        """
        # unary minus is at the beginning of an expression,after an opening parenthesis or after another unary minus
        if (
            not expression_list
            or expression_list[-1] == "("
            or isinstance(expression_list[-1], UnaryMinus)
        ):
            return "unary_minus"
        # subtraction is after a number, a closing parenthesis or a postfix operator
        if (
            expression_list[-1] == ")"
            or isinstance(expression_list[-1], (int, float))
            or isinstance(expression_list[-1], MathOperation)
            and expression_list[-1].position == Position.POSTFIX
        ):
            return "subtract_minus"
        # Return the remaining minus type.
        return "sign_minus"
