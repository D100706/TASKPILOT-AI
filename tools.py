import ast
import operator
from pathlib import Path

_ALLOWED = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
    ast.USub: operator.neg, ast.UAdd: operator.pos,
}

def _safe_eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED:
        return _ALLOWED[type(node.op)](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED:
        return _ALLOWED[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Only basic arithmetic expressions are supported.")

def calculate(instruction: str):
    """Extract and safely evaluate a basic arithmetic expression."""
    candidates = []
    for line in instruction.splitlines():
        cleaned = line.lower().replace("calculate", "").replace("compute", "").replace("what is", "")
        cleaned = cleaned.replace("multiply", "").replace("add", "")
        candidates.append(cleaned.strip().rstrip("?."))
    expression = next((x for x in candidates if x and any(c.isdigit() for c in x)), "")
    if not expression:
        raise ValueError("No arithmetic expression found. Example: calculate 12 * (5 + 3)")
    tree = ast.parse(expression, mode="eval")
    return _safe_eval(tree.body)

def read_text_file(filename: str) -> str:
    data_dir = (Path(__file__).parent / "data").resolve()
    target = (data_dir / filename).resolve()
    if data_dir not in target.parents or target.suffix.lower() != ".txt":
        raise ValueError("For safety, only .txt files inside the data folder can be read.")
    if not target.exists():
        raise FileNotFoundError(f"File not found in data/: {filename}")
    return target.read_text(encoding="utf-8")
