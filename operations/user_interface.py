from .calculation_process import CalculationProcess


class UserInterface:
    """Handles user input and displays calculation results."""

    @staticmethod
    def run_calculator() -> None:
        """Run the calculator until the user enters 'done'."""

        expression = input("Enter an expression or type 'done' to exit: ")
        while expression.strip().lower() != "done":
            result = CalculationProcess.calculate(expression)
            if isinstance(result, str):
                print(result)
            else:
                # Remove spaces and tabs before displaying the expression.
                expression = expression.replace(" ", "").replace("\t", "")

                # Display whole numbers without the decimal part.
                if str(result).endswith(".0"):
                    print(f"{expression} = {int(result)}")
                else:
                    print(f"{expression} = {result}")

            expression = input("Please enter your expression: ")
