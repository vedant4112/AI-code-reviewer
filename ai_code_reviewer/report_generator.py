import json
from ai_code_reviewer.suggestion_engine import suggest_fix

def generate_json_report(results):

    enhanced = {}

    for file, data in results.items():

        enhanced[file] = {
            "complexity": data["complexity"],
            "issues": []
        }

        for issue in data["issues"]:
            enhanced[file]["issues"].append({
                "issue": issue,
                "suggestion": suggest_fix(issue)
            })

    with open("report.json", "w") as f:
        json.dump(enhanced, f, indent=4)


def generate_html_report(results):

    html = "<h1>AI Code Review Report</h1>"

    for file, data in results.items():

        html += f"<h2>{file}</h2>"
        html += f"<p>Complexity: {data['complexity']}</p>"
        html += "<ul>"

        for issue in data["issues"]:
            suggestion = suggest_fix(issue)
            html += f"<li><b>{issue}</b><br>Suggestion: {suggestion}</li>"

        html += "</ul>"

    with open("report.html", "w") as f:
        f.write(html)