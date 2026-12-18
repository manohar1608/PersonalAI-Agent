
from datetime import datetime
import ast
import operator


def get_current_time():
    return datetime.now().strftime("%I:%M %p")


def get_current_date():
    return datetime.now().strftime("%d %B %Y")


def calculate(expression):

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def evaluate(node):

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value

        if isinstance(node, ast.BinOp):
            if type(node.op) in allowed_operators:
                left = evaluate(node.left)
                right = evaluate(node.right)
                return allowed_operators[type(node.op)](
                    left, right
                )

        if isinstance(node, ast.UnaryOp):
            if type(node.op) in allowed_operators:
                return allowed_operators[type(node.op)](
                    evaluate(node.operand)
                )

        raise ValueError("Unsupported mathematical expression")

    tree = ast.parse(expression, mode="eval")

    return evaluate(tree.body)
