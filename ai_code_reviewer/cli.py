import os
import sys
from colorama import Fore, Style, init
from ai_code_reviewer.analyzer import analyze_code
from ai_code_reviewer.report_generator import generate_json_report, generate_html_report

init()

def print_issue(issue):

    if issue["type"] == "ERROR":
        color = Fore.RED
    elif issue["type"] == "WARNING":
        color = Fore.YELLOW
    else:
        color = Fore.CYAN

    print(color + f"[{issue['type']}] Line {issue['line']} - {issue['message']}" + Style.RESET_ALL)


def scan_project(project_path):

    results = {}
    total_files = 0
    total_issues = 0

    for root, dirs, files in os.walk(project_path):

        for file in files:

            if file.endswith(".py"):

                total_files += 1
                path = os.path.join(root, file)

                with open(path, "r") as f:
                    code = f.read()

                issues, complexity = analyze_code(code)

                results[file] = {
                    "issues": issues,
                    "complexity": complexity
                }

                print(f"\nReviewing: {file}")

                for issue in issues:
                    print_issue(issue)

                total_issues += len(issues)

                print(f"Complexity: {complexity}")

    print("\nSummary")
    print("Files scanned:", total_files)
    print("Total issues:", total_issues)

    return results


def main():

    if len(sys.argv) < 2:
        print("Usage: python ai_reviewer.py <project_path>")
        return

    project_path = sys.argv[1]

    if not os.path.exists(project_path):
        print("Error: Path does not exist")
        return

    results = scan_project(project_path)

    generate_json_report(results)
    generate_html_report(results)

    print("\nReports generated: report.json and report.html")


if __name__ == "__main__":
    main()