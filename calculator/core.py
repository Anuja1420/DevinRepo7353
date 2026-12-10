"""Safe arithmetic expression evaluation for the calculator app."""

import ast
import operator

_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


class CalculatorError(Exception):
    """Raised when an expression cannot be evaluated."""


def evaluate(expression: str) -> float:
    """Evaluate a basic arithmetic expression and return its numeric result.

    Supports +, -, *, /, %, **, parentheses, unary +/-, and int/float literals.
    Raises CalculatorError for invalid or unsafe input and division by zero.
    """
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise CalculatorError("Invalid expression") from exc
    try:
        return _eval(tree.body)
    except ZeroDivisionError as exc:
        raise CalculatorError("Cannot divide by zero") from exc


def _eval(node: ast.AST) -> float:
    if isinstance(node, ast.BinOp):
        op = _BIN_OPS.get(type(node.op))
        if op is None:
            raise CalculatorError("Unsupported operator")
        return op(_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp):
        op = _UNARY_OPS.get(type(node.op))
        if op is None:
            raise CalculatorError("Unsupported operator")
        return op(_eval(node.operand))
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    raise CalculatorError("Invalid expression")


def format_result(value: float) -> str:
    """Format a result for display, dropping a trailing '.0' for whole numbers."""
    if isinstance(value, float) and value.is_integer() and abs(value) < 1e16:
        return str(int(value))
    return str(value)
