# Practical 9: AI Unit Testing and Bug Detection (OpenAI API)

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

print("Paste Python source code below (type END on a new line when done):")
lines = []
while True:
    line = input()
    if line.strip() == "END":
        break
    lines.append(line)

source_code = "\n".join(lines).strip()
if not source_code:
    print("Source code cannot be empty.")
    raise SystemExit(0)

print("\n1. Generate Unit Tests")
print("2. Detect Bugs and Suggest Fixes")
print("3. Both")
choice = input("Enter choice (1/2/3): ").strip()

tasks = {
    "1": "Generate Python unittest test cases covering normal, boundary, and invalid inputs.",
    "2": "Identify potential bugs, logical errors, and edge cases, and suggest fixed code.",
    "3": "1) Identify potential bugs and suggest fixes. 2) Generate Python unittest test cases.",
}

if choice not in tasks:
    print("Invalid choice.")
    raise SystemExit(0)

prompt = f"Task: {tasks[choice]}\n\nPython Code:\n```python\n{source_code}\n```"

try:
    print("\nAnalyzing code...")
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
# 1. Start the program and load OPENAI_API_KEY from environment variables.
# 2. Initialize the OpenAI client.
# 3. Accept multi-line Python source code from the user until 'END' is entered.
# 4. Ask the user to choose Unit Test Generation, Bug Detection, or Both.
# 5. Build a prompt containing the Python source code and selected analysis task.
# 6. Send the prompt to the OpenAI API and handle any API errors safely.
# 7. Display the identified bugs, suggested fixes, and unittest cases.
# 8. Stop.
# -----------------------------------------
