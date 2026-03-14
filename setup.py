from setuptools import setup, find_packages

setup(
    name="ai-code-reviewer",
    version="1.0",
    packages=find_packages(),
    install_requires=[
        "colorama"
    ],
    entry_points={
        "console_scripts": [
            "ai-review=ai_code_reviewer.cli:main"
        ]
    },
)