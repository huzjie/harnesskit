"""Safe arithmetic expression evaluator (no eval of names)."""
from __future__ import annotations

import ast
import operator

from ..base import Tool, ToolParam
from ...utils.errors import ToolError

_OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
    ast.USub: operator.neg, ast.UAdd: operator.pos, ast.FloorDiv: operator.floordiv,
}


def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.operand))
    raise ValueError("unsupported expression")


class CalculatorTool(Tool):
    name = "calculator"
    description = "Evaluate a safe arithmetic expression."
    params = [ToolParam("expression", "string", "e.g. (2+3)*4", required=True)]

    async def run(self, arguments, sandbox=None, **kw):
        expr = arguments.get("expression", "")
        try:
            return _eval(ast.parse(expr, mode="eval").body)
        except Exception as e:
            raise ToolError(f"invalid expression: {e}") from e
