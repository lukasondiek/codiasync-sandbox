import time

import pytest

from app.evaluator import CalcError, safe_eval


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 3 * 4", 14),
        ("(1 + 2) * (3 + 4)", 21),
        ("5 - 3 / 2", 3.5),
        ("10 // 3", 3),
        ("2 ** 3", 8),
        ("4 % 3", 1),
        ("-5 + 2", -3),
        ("  7  ", 7),
    ],
)
def test_valid_expressions(expression, expected):
    assert safe_eval(expression) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "10 / 0",
        "5 // 0",
        "5 % 0",
        "0 ** -1",
        "2 +",
        "",
        "   ",
        "__import__('os')",
        "abs(-1)",
        "True + 1",
        "'a' * 3",
        "9 ** 9 ** 9",
        "2 ** 101",
        "1" * 201,
        "1e308 * 10",
    ],
)
def test_rejected_expressions(expression):
    with pytest.raises(CalcError):
        safe_eval(expression)


def test_dangerous_exponent_is_rejected_quickly():
    start = time.perf_counter()
    with pytest.raises(CalcError):
        safe_eval("9 ** 9 ** 9")
    assert time.perf_counter() - start < 1
