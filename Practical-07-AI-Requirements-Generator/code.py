"""
Practical 7: AI-Based Requirements Generator
Command-line application using the OpenAI API to generate Software Requirement
Specifications (SRS), User Stories, and Software Documentation from user input.
"""

import os
from dotenv import load_dotenv
from openai import APIConnectionError, AuthenticationError, OpenAI, OpenAIError, RateLimitError

# Load environment variables from a .env file if present
load_dotenv()

DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def create_openai_client():
    """Initialize and return an OpenAI client using the OPENAI_API_KEY environment variable."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY environment variable is not set.\n"
            "Set it in PowerShell using: $env:OPENAI_API_KEY='your_api_key_here'"
        )
    base_url = os.getenv("OPENAI_BASE_URL")
    return OpenAI(api_key=api_key, base_url=base_url) if base_url else OpenAI(api_key=api_key)


def generate_ai_response(client, system_role, user_prompt):
    """Send a prompt to the OpenAI Chat Completions API and return the text response."""
    response = client.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[
            {"role": "system", "content": system_role},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.4,
    )
    return response.choices[0].message.content.strip()


def build_prompt(project_idea, choice):
    """Build a structured prompt based on the user's selected output type."""
    if choice == "1":
        task = (
            "Generate a structured Software Requirement Specification (SRS) including: "
            "1) Project Purpose & Scope, 2) User Personas/Actors, "
            "3) Functional Requirements (numbered FR-1, FR-2...), "
            "4) Non-Functional Requirements (Security, Performance, Usability), and "
            "5) System Constraints & Assumptions."
        )
    elif choice == "2":
        task = (
            "Generate Agile User Stories in the format "
            "'As a <role>, I want <feature>, so that <benefit>'. "
            "Include clear Acceptance Criteria for each user story and priority (High/Medium/Low)."
        )
    elif choice == "3":
        task = (
            "Generate clear Software Documentation including: "
            "1) System Overview, 2) High-Level Architecture & Modules, "
            "3) Data Flow Summary, and 4) Setup & Usage Guidelines."
        )
    else:
        task = (
            "Generate a complete software engineering package with three clearly separated sections:\n"
            "Section 1: Software Requirement Specification (SRS) (Purpose, Functional & Non-Functional Requirements)\n"
            "Section 2: Agile User Stories with Acceptance Criteria\n"
            "Section 3: Software Documentation (System Overview, Modules, and Usage Notes)"
        )

    return f"Project Description:\n{project_idea}\n\nTask:\n{task}"


def main():
    print("=== AI-Based Requirements Generator ===")

    try:
        client = create_openai_client()
    except EnvironmentError as err:
        print(f"\nConfiguration Error: {err}")
        return

    while True:
        print("\nChoose what you want to generate:")
        print("1. Software Requirement Specification (SRS)")
        print("2. Agile User Stories")
        print("3. Software Documentation")
        print("4. Generate All (SRS + User Stories + Documentation)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()
        if choice == "5":
            print("Exiting AI Requirements Generator.")
            break
        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please enter a number from 1 to 5.")
            continue

        project_idea = input("\nEnter your project idea / problem statement:\n> ").strip()
        if not project_idea:
            print("Project description cannot be empty.")
            continue

        prompt = build_prompt(project_idea, choice)
        system_role = (
            "You are an expert Software Business Analyst and Technical Writer. "
            "Provide clear, well-structured, college-project-friendly outputs."
        )

        print("\nGenerating requirements using AI, please wait...")
        try:
            output = generate_ai_response(client, system_role, prompt)
            print("\n" + "=" * 60)
            print(output)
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
# 1. Start the program and load environment variables using python-dotenv.
# 2. Read the OPENAI_API_KEY from the environment (without hardcoding any key)
#    and create an OpenAI client instance.
# 3. Display a CLI menu allowing the user to select SRS, User Stories,
#    Software Documentation, or All Three.
# 4. Accept the project idea or problem statement from the user in the terminal.
# 5. Construct a tailored prompt based on the user's selection and send it to
#    the OpenAI Chat Completions API.
# 6. Handle potential API exceptions (authentication, rate limit, connection errors).
# 7. Print the formatted AI-generated requirements and documentation clearly.
# 8. Repeat until the user chooses Exit, then stop.
# -----------------------------------------
