# Practical 8: AI Code Generator and Reviewer (OpenAI API)

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("Error: Set OPENAI_API_KEY environment variable first.")
    raise SystemExit(0)

client = OpenAI(api_key=api_key)
model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def ask_ai(prompt):
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content


print("1. Generate Source Code")
print("2. Review Existing Code")
choice = input("Enter choice (1/2): ").strip()
language = input("Enter programming language (e.g. Python): ").strip() or "Python"

if choice == "1":
    req = input("Enter programming requirement: ").strip()
    if not req:
        print("Requirement cannot be empty.")
        raise SystemExit(0)
    prompt = f"Write clean, commented {language} code for: {req}. Also give a brief explanation."
elif choice == "2":
    print("Paste code below (type END on a new line when done):")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    code = "\n".join(lines).strip()
    if not code:
        print("Source code cannot be empty.")
        raise SystemExit(0)
    prompt = (
        f"Review this {language} code for bugs, edge cases, readability, and suggest fixes:\n\n{code}"
    )
else:
    print("Invalid choice.")
    raise SystemExit(0)

try:
    print("\nProcessing...")
    result = ask_ai(prompt)
    print("\n" + "=" * 50)
    print(result)
    print("=" * 50)
except Exception as error:
    print("API Error:", error)


# -----------------------------------------
# WORKING PROCEDURE:
# 1. Start the program and load OPENAI_API_KEY from environment variables.
# 2. Initialize the OpenAI API client.
# 3. Display options for (1) Generate Source Code and (2) Review Existing Code.
# 4. Ask the user for the programming language and either a requirement or source code.
# 5. Construct a prompt based on the selected option.
# 6. Send the prompt to the OpenAI API inside a try-except block.
# 7. Display the generated source code or code review suggestions clearly.
# 8. Stop.
# -----------------------------------------
