"""Safe arithmetic expression evaluator (no eval)."""

import ast
import math
from collections.abc import Callable

MAX_EXPRESSION_LENGTH = 200
MAX_EXPONENT = 100

Number = int | float


class CalcError(Exception):
    """A user-visible calculation problem."""


def _divide(a: Number, b: Number) -> Number:
    if b == 0:
        raise CalcError("Division by zero")
    return a / b


def _floor_divide(a: Number, b: Number) -> Number:
    if b == 0:
        raise CalcError("Division by zero")
    return a // b


def _modulo(a: Number, b: Number) -> Number:
    if b == 0:
        raise CalcError("Division by zero")
    return a % b


def _power(a: Number, b: Number) -> Number:
    if abs(b) > MAX_EXPONENT:
        raise CalcError(f"Exponent too large (max {MAX_EXPONENT})")
    if a == 0 and b < 0:
        raise CalcError("Zero cannot be raised to a negative power")
    return a**b


_BINARY_OPS: dict[type[ast.operator], Callable[[Number, Number], Number]] = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: _divide,
    ast.FloorDiv: _floor_divide,
    ast.Mod: _modulo,
    ast.Pow: _power,
}


def _eval_node(node: ast.AST) -> Number:
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, int | float):
            raise CalcError("Only numeric literals are allowed")
        return node.value
    if isinstance(node, ast.UnaryOp):
        operand = _eval_node(node.operand)
        if isinstance(node.op, ast.UAdd):
            return +operand
        if isinstance(node.op, ast.USub):
            return -operand
        raise CalcError(f"Unsupported unary operator: {type(node.op).__name__}")
    if isinstance(node, ast.BinOp):
        op = _BINARY_OPS.get(type(node.op))
        if op is None:
            raise CalcError(f"Unsupported operator: {type(node.op).__name__}")
        try:
            return op(_eval_node(node.left), _eval_node(node.right))
        except OverflowError as exc:
            raise CalcError("Result too large") from exc
    raise CalcError(f"Unsupported syntax: {type(node).__name__}")


def safe_eval(expression: str) -> Number:
    """Evaluate +, -, *, /, //, %, ** and parentheses on numbers."""
    expression = expression.strip()
    if not expression:
        raise CalcError("Expression is empty")
    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise CalcError(f"Expression too long (max {MAX_EXPRESSION_LENGTH} characters)")
    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, ValueError) as exc:
        raise CalcError("Syntax error") from exc
    result = _eval_node(tree)
    if isinstance(result, float) and not math.isfinite(result):
        raise CalcError("Result is not a finite number")
    return result
