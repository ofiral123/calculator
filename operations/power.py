from .binary_operation import BinaryOperation


class Power(BinaryOperation):
    symbol = "^"
    priority = 3

    def calculate(self, operands: list[float]) -> float:
        # Checks if the result would be complex
        if operands[0] < 0 and operands[1] % 1 != 0:
            raise ValueError("Power result must be a real number")

        return pow(operands[0], operands[1])
