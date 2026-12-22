import pytest

from operations.calculation_process import CalculationProcess


@pytest.mark.parametrize(
    "expression, expected_error",
    [
        ("", "Syntax error: Empty expression"),
        (" \t ", "Syntax error: Empty expression"),
        ("abc", "Syntax error: Unknown character"),
        ("3^*2", "Syntax error: * cannot appear after ^"),
        ("8/(3-3)", "Undefined calculation: Cannot divide by zero"),
    ],
)
def test_invalid_expressions(expression, expected_error):
    result = CalculationProcess.calculate(expression)

    assert isinstance(result, str)
    assert result.startswith(expected_error)


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2+3", 5),
        ("3-8", -5),
        ("4*3", 12),
        ("7/2", 3.5),
        ("2^3", 8),
        ("17%5", 2),
        ("3$8", 8),
        ("3&8", 3),
        ("4@5", 4.5),
        ("~7", -7),
        ("0!", 1),
        ("-2^2", -4),
        ("2^-3", 0.125),
        ("2.3#", 5),
        ("99##", 9),
    ],
)
def test_simple_expressions(expression, expected):
    result = CalculationProcess.calculate(expression)

    assert result == expected


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2 + 5 * (8 - 3) - 18 / (2 + 1)^2", 25),
        ("((12 + 8) / (7 - 3) + 2) * (9 - 5)", 28),
        ("2^3^2 - (24 / 4 * 2) + (9 - 6)", 55),
        ("(30 - 8 - 5) * (18 / 3 / 2) + 12", 63),
        ("(2^7 % 4) + (17 % 5) * (9 - 3)", 20),
        ("((9 $ 4) - (3 & 8)) * ((7 @ 5) + 2)", 48),
        ("(4 $ 10 & 6) + (2 @ 8 $ 7) * (5 - 2)", 27),
        ("(-2^2) + (-2)^2 * (3 + 5) - 7", 21),
        ("(2 + -2^2) * (4 - 1) - 2 * -(3 + 4)", 32),
        ("(--3 + 8--2) * (10---4) - 5", 73),
        ("~(8 - 3) + (~-3!) * (6 + 4) / 2", 25),
        ("(3!! / 5!) + (5.0! - 4!) / 3!", 22),
        ("(-123# + 99##) * (42# - 10#)", 15),
        ("(5!# + 12#!) * (3.4# + 20#)", 81),
        ("((10^-7)# + 0.000025#) * (6 - 2)", 32),
        ("(.5 + 1.25)\t* (8 / 2) - 7.5 / (3 + 2)", 5.5),
        ("(0.1 + 0.2) * (8 - 3) - (1 / 4)", pytest.approx(1.25)),
        ("(23! % 10) + (24! / 23!) - (3! * 2)", 12),
        ("((18014398509481986 / 2) % 2) + (10^23) % 10", 1),
        ("(9007199254740993.0 @ 9007199254740997) % (2 + 2)", 3),
    ],
)
def test_complex_expressions(expression, expected):
    result = CalculationProcess.calculate(expression)

    assert result == expected
