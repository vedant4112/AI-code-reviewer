import ast
from ai_code_reviewer.complexity import calculate_complexity

def analyze_code(code):

    issues = []

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        issues.append({
            "type": "ERROR",
            "message": f"Syntax Error: {e.msg}",
            "line": e.lineno
        })
        return issues, 0

    complexity = calculate_complexity(tree)

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            if not ast.get_docstring(node):
                issues.append({
                    "type": "WARNING",
                    "message": f"Function '{node.name}' missing docstring",
                    "line": node.lineno
                })

            if len(node.args.args) > 4:
                issues.append({
                    "type": "WARNING",
                    "message": f"Function '{node.name}' has too many parameters",
                    "line": node.lineno
                })

        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                issues.append({
                    "type": "INFO",
                    "message": "Division detected (check divide by zero)",
                    "line": node.lineno
                })

    return issues, complexity