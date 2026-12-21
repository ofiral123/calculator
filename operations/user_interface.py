from .calculation_process import CalculationProcess


class UserInterface:
    @staticmethod
    def run_calculator() -> None:
        expression = input("Enter an expression or type 'done' to exit: ")
        while expression.strip().lower() != "done":
            result = CalculationProcess.calculate(expression)
            if type(result) == str:
                print(result)
            else:
                expression = expression.replace(" ", "").replace("\t", "")
                if str(result).endswith(".0"):
                    print(f"{expression} = {int(result)}")
                else:
                    print(f"{expression} = {result}")

            expression = input("Please enter your expression: ")