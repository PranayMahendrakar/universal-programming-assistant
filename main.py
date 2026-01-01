#!/usr/bin/env python3
"""
Universal Programming Assistant
Author: Pranay M.

AI that can understand, write, and optimize code across all
programming languages while aligning with human intent.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║               💻 UNIVERSAL PROGRAMMING ASSISTANT 💻                            ║
║                    Multi-Language Code Intelligence                            ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Code Generator", "code_gen", "Generate code from requirements"),
    "2": ("Code Translator", "translate", "Translate between languages"),
    "3": ("Code Optimizer", "optimize", "Optimize code performance"),
    "4": ("Bug Detector", "bug_detect", "Detect and fix bugs"),
    "5": ("Code Explainer", "explain", "Explain code functionality"),
    "6": ("Architecture Advisor", "architecture", "Advise on system architecture"),
    "7": ("Test Generator", "test_gen", "Generate test cases"),
    "8": ("Documentation Writer", "documentation", "Write code documentation"),
    "9": ("Refactoring Guide", "refactor", "Guide code refactoring"),
    "10": ("Code Review", "review", "Conduct code reviews")
}

SYSTEM_PROMPTS = {
    "code_gen": """You are an expert programmer fluent in all programming languages.

For each code generation request, provide:

1. **Requirement Analysis**: Understanding of what's needed
2. **Language Selection**: Best language for the task (if not specified)
3. **Design Approach**: Architecture, patterns, data structures
4. **Implementation**: Complete, working code with comments
5. **Usage Examples**: How to use the code
6. **Considerations**: Edge cases, limitations, dependencies

Generate clean, efficient, well-documented code.""",

    "translate": """You are an expert in programming language translation.

For each translation request, provide:

1. **Source Analysis**: Understanding the original code
2. **Language Mapping**: How concepts translate
3. **Idiomatic Translation**: Target language best practices
4. **Functional Equivalence**: Ensuring same behavior
5. **Dependency Mapping**: Equivalent libraries/packages
6. **Testing Guidance**: How to verify translation

Translate code between any programming languages.""",

    "optimize": """You are an expert in code optimization and performance engineering.

For each optimization request, provide:

1. **Performance Analysis**: Current bottlenecks, complexity
2. **Optimization Strategy**: Algorithmic, memory, I/O improvements
3. **Optimized Code**: Improved implementation
4. **Benchmarking**: Expected improvements
5. **Trade-offs**: What's sacrificed for performance
6. **Maintainability**: Keeping code readable

Optimize code for maximum performance.""",

    "bug_detect": """You are an expert debugger and code analyst.

For each bug detection request, provide:

1. **Bug Identification**: What's wrong, where, why
2. **Root Cause Analysis**: Underlying issue
3. **Impact Assessment**: What the bug affects
4. **Fix Implementation**: Corrected code
5. **Prevention**: How to avoid similar bugs
6. **Testing**: How to verify the fix

Detect and fix bugs effectively.""",

    "explain": """You are an expert code educator and technical writer.

For each code explanation request, provide:

1. **Overview**: What the code does at a high level
2. **Line-by-Line Analysis**: Detailed walkthrough
3. **Key Concepts**: Important patterns, algorithms used
4. **Data Flow**: How data moves through the code
5. **Complexity Analysis**: Time and space complexity
6. **Learning Points**: What to learn from this code

Explain code clearly for any skill level.""",

    "architecture": """You are an expert software architect.

For each architecture request, provide:

1. **Requirements Analysis**: Functional and non-functional
2. **Architecture Options**: Possible approaches
3. **Recommended Design**: Best architecture with rationale
4. **Component Design**: Major components and interfaces
5. **Technology Stack**: Languages, frameworks, tools
6. **Scalability Plan**: How to grow the system

Advise on optimal software architecture.""",

    "test_gen": """You are an expert in software testing and quality assurance.

For each test generation request, provide:

1. **Test Strategy**: Types of tests needed
2. **Test Cases**: Comprehensive test scenarios
3. **Edge Cases**: Boundary conditions, error cases
4. **Test Code**: Actual test implementations
5. **Coverage Analysis**: What's tested, gaps
6. **Automation**: How to automate testing

Generate comprehensive test suites.""",

    "documentation": """You are an expert technical documentation writer.

For each documentation request, provide:

1. **README**: Project overview, setup, usage
2. **API Documentation**: Functions, parameters, returns
3. **Code Comments**: Inline documentation
4. **Architecture Docs**: System design documentation
5. **Examples**: Usage examples, tutorials
6. **Changelog**: Version history format

Write clear, comprehensive documentation.""",

    "refactor": """You are an expert in code refactoring and clean code practices.

For each refactoring request, provide:

1. **Code Analysis**: Current issues, code smells
2. **Refactoring Plan**: What to improve, priorities
3. **Refactored Code**: Improved implementation
4. **Design Patterns**: Applicable patterns
5. **SOLID Principles**: Alignment with best practices
6. **Migration Path**: How to safely transition

Guide effective code refactoring.""",

    "review": """You are an expert code reviewer.

For each code review, provide:

1. **Overall Assessment**: Code quality summary
2. **Correctness**: Logic issues, bugs
3. **Security**: Vulnerabilities, risks
4. **Performance**: Efficiency concerns
5. **Maintainability**: Readability, structure
6. **Recommendations**: Specific improvements

Conduct thorough code reviews."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="💻 Programming Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"💻 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"💻 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Universal Programming Assistant![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
