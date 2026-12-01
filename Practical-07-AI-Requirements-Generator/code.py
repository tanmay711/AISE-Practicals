# Practical 7: AI-Based Requirements Generator (OpenAI API)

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

project = input("Enter project description: ").strip()
if not project:
    print("Project description cannot be empty.")
    raise SystemExit(0)

print("\nChoose output type:")
print("1. Software Requirements Specification (SRS)")
print("2. User Stories")
print("3. Software Documentation")
choice = input("Enter choice (1/2/3): ").strip()

prompts = {
    "1": "Create a Software Requirements Specification (SRS) with Overview, Functional Requirements, and Non-Functional Requirements.",
    "2": "Create 5 Agile User Stories (As a / I want / So that) with Acceptance Criteria.",
    "3": "Create Software Documentation with Project Overview, Modules, Workflow, and Setup Steps.",
}

if choice not in prompts:
    print("Invalid choice.")
    raise SystemExit(0)

prompt = f"Project: {project}\n\nTask: {prompts[choice]}"

try:
    print("\nGenerating response...")
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    print("\n" + "=" * 50)
    print(response.choices[0].message.content)
    print("=" * 50)
except Exception as error:
    print("API Error:", error)


# -----------------------------------------
# WORKING PROCEDURE:
# 1. Start the program and import os, dotenv, and OpenAI libraries.
# 2. Load the OPENAI_API_KEY from environment variables and initialize the OpenAI client.
# 3. Accept the project description from the user and validate that it is not empty.
# 4. Display a menu to select SRS, User Stories, or Software Documentation.
# 5. Construct a structured prompt using the project description and chosen document type.
# 6. Send the prompt to the OpenAI Chat Completions API inside a try-except block.
# 7. Display the formatted AI-generated response in the terminal and handle any API errors.
# 8. Stop.
# -----------------------------------------
