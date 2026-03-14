# AI Code Reviewer

AI Code Reviewer is a Python CLI tool that analyzes Python projects and detects potential code issues using static analysis techniques.

## Features

- Static code analysis using Python AST
- Cyclomatic complexity detection
- Missing docstring detection
- Risky operation detection (division)
- Colored terminal output
- HTML and JSON report generation
- CLI interface

## Installation

Clone the repository

git clone https://github.com/yourusername/ai-code-reviewer

Install dependencies

pip install -r requirements.txt

Install tool locally

pip install -e .

## Usage

Run the tool on any Python project

ai-review ./sample_project

## Example Output

[ERROR] Line 1 - Syntax Error  
[WARNING] Missing docstring  
[INFO] Division detected

## Technologies Used

- Python
- AST Parsing
- Static Code Analysis
- CLI Tool Development