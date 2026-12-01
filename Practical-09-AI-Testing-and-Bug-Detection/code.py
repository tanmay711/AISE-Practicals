"""
Practical 9: AI Unit Testing and Bug Detection
Command-line application using the OpenAI API to accept Python source code,
generate unit test cases, identify potential bugs, and suggest fixes.
"""

import os
from dotenv import load_dotenv
from openai import APIConnectionError, AuthenticationError, OpenAI, OpenAIError, RateLimitError

load_dotenv()

DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def create_openai_client():
    """Initialize OpenAI client using OPENAI_API_KEY from environment variables."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY environment variable is not set.\n"
            "Set it in PowerShell using: $env:OPENAI_API_KEY='your_api_key_here'"
        )
    base_url = os.getenv("OPENAI_BASE_URL")
    return OpenAI(api_key=api_key, base_url=base_url) if base_url else OpenAI(api_key=api_key)


def call_ai(client, system_role, user_prompt):
    """Call OpenAI Chat Completions API and return the response string."""
    response = client.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[
            {"role": "system", "content": system_role},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content.strip()


def get_python_source():
    """Read Python source code from a file path or multi-line terminal input."""
    print("\nHow would you like to provide Python source code?")
    print("  1. Paste Python code in terminal")
    print("  2. Provide path to a .py file")
    choice = input("Enter choice (1/2): ").strip()

    if choice == "2":
        file_path = input("Enter Python file path: ").strip().strip('"')
        if not os.path.isfile(file_path):
            print(f"File not found: {file_path}")
            return ""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except OSError as err:
            print(f"Error reading file: {err}")
            return ""

    print("Paste your Python code below. Type 'END' on a new line when done:")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def build_testing_prompt(source_code, mode):
    """Create a prompt for generating unit tests, detecting bugs, or both."""
    if mode == "1":
        instruction = (
            "Generate comprehensive Python unit test cases using the built-in 'unittest' "
            "framework. Cover normal cases, boundary/edge cases, and invalid input handling."
        )
    elif mode == "2":
        instruction = (
            "Analyze the Python code for potential bugs, logical errors, runtime exceptions, "
            "and edge-case failures. List each issue clearly and provide corrected Python code."
        )
    else:
        instruction = (
            "Perform two tasks clearly separated into sections:\n"
            "Section 1 - Bug Detection & Suggested Fixes: Identify all potential bugs, "
            "edge cases, or errors and provide the fixed Python code.\n"
            "Section 2 - Unit Test Cases: Write runnable Python 'unittest' test cases "
            "covering normal, edge, and failure cases."
        )

    return f"Python Source Code:\n```python\n{source_code}\n```\n\nTask:\n{instruction}"


def main():
    print("=== AI Unit Testing and Bug Detection ===")

    try:
        client = create_openai_client()
    except EnvironmentError as err:
        print(f"\nConfiguration Error: {err}")
        return

    while True:
        print("\nMenu:")
        print("1. Generate Unit Test Cases")
        print("2. Detect Potential Bugs and Suggest Fixes")
        print("3. Both (Unit Tests + Bug Detection & Fixes)")
        print("4. Exit")

        mode = input("Enter your choice (1-4): ").strip()
        if mode == "4":
            print("Exiting AI Testing and Bug Detection tool.")
            break
        if mode not in {"1", "2", "3"}:
            print("Invalid choice. Please enter a number between 1 and 4.")
            continue

        source_code = get_python_source()
        if not source_code:
            print("Source code cannot be empty.")
            continue

        system_role = (
            "You are an expert Python QA Engineer and Software Debugger. "
            "Give accurate bug explanations, clean fixes, and runnable unittest test suites."
        )
        prompt = build_testing_prompt(source_code, mode)

        print("\nAnalyzing Python code with AI, please wait...")
        try:
            result = call_ai(client, system_role, prompt)
            print("\n" + "=" * 60)
            print(result)
            print("=" * 60)
        except AuthenticationError:
            print("API Error: Invalid OpenAI API key. Please check OPENAI_API_KEY.")
        except RateLimitError:
            print("API Error: Rate limit or quota exceeded. Please try again later.")
        except APIConnectionError:
            print("API Error: Network connection failed. Check your internet connection.")
        except OpenAIError as err:
            print(f"OpenAI API Error: {err}")
        except Exception as err:
            print(f"Unexpected Error: {err}")


if __name__ == "__main__":
    main()


# -----------------------------------------
# WORKING PROCEDURE:
# 1. Start the program and load environment variables via python-dotenv.
# 2. Initialize the OpenAI API client using OPENAI_API_KEY from the environment.
# 3. Display a menu allowing the user to generate unit tests, detect bugs and fixes, or both.
# 4. Accept Python source code from the user via terminal paste or a .py file path.
# 5. Construct an analysis prompt with the submitted source code and chosen task.
# 6. Send the request to the OpenAI Chat Completions API and handle any API exceptions.
# 7. Display the generated unittest cases and/or bug report with suggested fixes.
# 8. Repeat until the user selects Exit, then stop.
# -----------------------------------------
