"""
Practical 8: AI Code Generator and Reviewer
Command-line application using the OpenAI API to:
1) Generate source code from a user-provided programming requirement.
2) Review user-submitted source code for bugs, readability, and improvements.
"""

import os
from dotenv import load_dotenv
from openai import APIConnectionError, AuthenticationError, OpenAI, OpenAIError, RateLimitError

load_dotenv()

DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def create_openai_client():
    """Create an OpenAI client using the OPENAI_API_KEY environment variable."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY environment variable is not set.\n"
            "Set it in PowerShell using: $env:OPENAI_API_KEY='your_api_key_here'"
        )
    base_url = os.getenv("OPENAI_BASE_URL")
    return OpenAI(api_key=api_key, base_url=base_url) if base_url else OpenAI(api_key=api_key)


def call_ai(client, system_role, user_prompt):
    """Send a chat completion request to OpenAI and return the generated text."""
    response = client.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[
            {"role": "system", "content": system_role},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


def read_multiline_or_file():
    """Allow the user to either enter a file path or paste multi-line code ending with END."""
    print("Choose code input method:")
    print("  1. Paste source code directly in terminal")
    print("  2. Load source code from a file path")
    method = input("Enter choice (1/2): ").strip()

    if method == "2":
        file_path = input("Enter file path: ").strip().strip('"')
        if not os.path.isfile(file_path):
            print(f"File not found: {file_path}")
            return ""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except OSError as err:
            print(f"Could not read file: {err}")
            return ""

    print("Paste your source code below. Type 'END' on a new line when finished:")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def handle_code_generation(client):
    """Accept a programming requirement and generate clean, commented source code."""
    language = input("\nEnter programming language (default: Python): ").strip() or "Python"
    requirement = input("Enter programming requirement:\n> ").strip()

    if not requirement:
        print("Requirement cannot be empty.")
        return

    system_role = (
        "You are a senior software developer. Write clean, beginner-friendly, "
        "well-commented code with brief usage examples."
    )
    prompt = (
        f"Programming Language: {language}\n"
        f"Requirement: {requirement}\n\n"
        "Provide:\n"
        "1. Complete source code with helpful comments.\n"
        "2. Brief explanation of how the code works.\n"
        "3. Sample input/output."
    )

    print("\nGenerating source code...")
    result = call_ai(client, system_role, prompt)
    print("\n" + "=" * 60)
    print(result)
    print("=" * 60)


def handle_code_review(client):
    """Accept user code and generate a detailed AI-based code review."""
    code = read_multiline_or_file()
    if not code:
        print("No source code provided for review.")
        return

    system_role = (
        "You are an experienced code reviewer. Provide constructive, accurate feedback "
        "covering bugs, edge cases, code quality, performance, and improved code."
    )
    prompt = (
        "Please review the following source code:\n\n"
        f"```\n{code}\n```\n\n"
        "Provide your review in these sections:\n"
        "1. Summary & Strengths\n"
        "2. Bugs or Edge-Case Issues Found\n"
        "3. Code Quality & Readability Suggestions\n"
        "4. Improved Version of the Code"
    )

    print("\nReviewing source code...")
    result = call_ai(client, system_role, prompt)
    print("\n" + "=" * 60)
    print(result)
    print("=" * 60)


def main():
    print("=== AI Code Generator and Reviewer ===")

    try:
        client = create_openai_client()
    except EnvironmentError as err:
        print(f"\nConfiguration Error: {err}")
        return

    while True:
        print("\nMenu:")
        print("1. Generate Source Code from Requirement")
        print("2. Review Existing Source Code")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()
        if choice == "3":
            print("Exiting AI Code Generator and Reviewer.")
            break

        try:
            if choice == "1":
                handle_code_generation(client)
            elif choice == "2":
                handle_code_review(client)
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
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
# 1. Start the program and load environment variables using python-dotenv.
# 2. Retrieve OPENAI_API_KEY from the environment and initialize the OpenAI client.
# 3. Display a menu with two core options: Code Generation and Code Review.
# 4. If Code Generation is selected:
#    a. Ask the user for the programming language and requirement description.
#    b. Send the requirement to the OpenAI API to generate commented code and explanation.
# 5. If Code Review is selected:
#    a. Allow the user to paste code in the terminal or load code from a file.
#    b. Send the code to the OpenAI API to identify bugs, quality issues, and fixes.
# 6. Catch and display clear messages for any API or input errors.
# 7. Display the AI output clearly and repeat until the user selects Exit.
# -----------------------------------------
