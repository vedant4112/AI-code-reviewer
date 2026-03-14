import ast

def calculate_complexity(tree):

    complexity = 1

    for node in ast.walk(tree):

        if isinstance(node, (ast.If, ast.For, ast.While, ast.And, ast.Or, ast.Try)):
            complexity += 1

    return complexity