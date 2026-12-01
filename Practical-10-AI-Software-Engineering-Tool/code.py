"""
Practical 10: Mini Project - AI-Assisted Software Engineering Tool
A clean Streamlit web application using the OpenAI API that integrates four tools:
1. AI Requirement Analyzer
2. AI Code Generator
3. AI Documentation Generator
4. AI Test Case Generator

Run with: streamlit run code.py
"""

import os
import streamlit as st
from dotenv import load_dotenv
from openai import APIConnectionError, AuthenticationError, OpenAI, OpenAIError, RateLimitError

load_dotenv()

DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def get_openai_client(runtime_api_key=""):
    """Return an OpenAI client using environment variable or optional sidebar session key."""
    api_key = runtime_api_key.strip() or os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return None
    base_url = os.getenv("OPENAI_BASE_URL")
    return OpenAI(api_key=api_key, base_url=base_url) if base_url else OpenAI(api_key=api_key)


def run_ai_task(client, model_name, system_role, user_prompt):
    """Call OpenAI Chat Completions API and handle errors cleanly inside Streamlit."""
    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_role},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content.strip(), None
    except AuthenticationError:
        return None, "Authentication failed: Invalid API key. Please verify OPENAI_API_KEY."
    except RateLimitError:
        return None, "Rate limit or quota exceeded. Please try again later."
    except APIConnectionError:
        return None, "Connection error: Unable to reach the AI API. Check your network."
    except OpenAIError as err:
        return None, f"OpenAI API error: {err}"
    except Exception as err:
        return None, f"Unexpected error: {err}"


def main():
    st.set_page_config(
        page_title="AI-Assisted Software Engineering Tool",
        page_icon="🛠️",
        layout="wide",
    )

    st.title("AI-Assisted Software Engineering Tool")
    st.caption("Mini Project: Requirements, Code Generation, Documentation, and Automated Testing")

    # Sidebar for API configuration
    with st.sidebar:
        st.header("Configuration")
        env_key_present = bool(os.getenv("OPENAI_API_KEY", "").strip())
        if env_key_present:
            st.success("OPENAI_API_KEY detected in environment.")
        else:
            st.warning("OPENAI_API_KEY not found in environment.")

        runtime_key = st.text_input(
            "Optional Session API Key",
            type="password",
            help="Used only for this browser session if OPENAI_API_KEY is not set.",
        )
        model_name = st.selectbox(
            "Select Model",
            options=[DEFAULT_MODEL, "gpt-4o-mini", "gpt-4o"],
            index=0,
        )
        st.markdown("---")
        st.info("Set `OPENAI_API_KEY` in your terminal or `.env` file before running.")

    client = get_openai_client(runtime_key)

    tab_req, tab_code, tab_doc, tab_test = st.tabs([
        "1. Requirement Analyzer",
        "2. Code Generator",
        "3. Documentation Generator",
        "4. Test Case Generator",
    ])

    # Tab 1: AI Requirement Analyzer
    with tab_req:
        st.subheader("AI Requirement Analyzer")
        req_input = st.text_area(
            "Describe your software project or problem statement:",
            height=150,
            placeholder="Example: Build a student attendance tracking system with QR check-in and monthly reports.",
        )
        if st.button("Analyze Requirements", key="btn_req"):
            if not client:
                st.error("Missing API key. Set OPENAI_API_KEY or enter a session key in the sidebar.")
            elif not req_input.strip():
                st.warning("Please enter a project description first.")
            else:
                with st.spinner("Analyzing requirements..."):
                    result, error = run_ai_task(
                        client,
                        model_name,
                        "You are an expert Software Business Analyst.",
                        (
                            "Analyze the following project description and output:\n"
                            "1. Functional Requirements\n"
                            "2. Non-Functional Requirements\n"
                            "3. User Stories with Acceptance Criteria\n"
                            "4. Potential Technical Risks\n\n"
                            f"Project Description:\n{req_input}"
                        ),
                    )
                if error:
                    st.error(error)
                else:
                    st.markdown(result)

    # Tab 2: AI Code Generator
    with tab_code:
        st.subheader("AI Code Generator")
        col1, col2 = st.columns([1, 3])
        with col1:
            language = st.selectbox("Language", ["Python", "Java", "C++", "JavaScript", "SQL"])
        with col2:
            code_prompt = st.text_area(
                "Enter programming requirement:",
                height=150,
                placeholder="Example: Implement a binary search function with input validation and docstring.",
            )
        if st.button("Generate Code", key="btn_code"):
            if not client:
                st.error("Missing API key. Set OPENAI_API_KEY or enter a session key in the sidebar.")
            elif not code_prompt.strip():
                st.warning("Please enter a programming requirement first.")
            else:
                with st.spinner("Generating code..."):
                    result, error = run_ai_task(
                        client,
                        model_name,
                        "You are a senior software engineer. Write clean, well-commented code.",
                        (
                            f"Write clean, beginner-friendly {language} code for the following requirement. "
                            "Include comments and a brief explanation.\n\n"
                            f"Requirement:\n{code_prompt}"
                        ),
                    )
                if error:
                    st.error(error)
                else:
                    st.markdown(result)

    # Tab 3: AI Documentation Generator
    with tab_doc:
        st.subheader("AI Documentation Generator")
        doc_source = st.text_area(
            "Paste source code or module summary to document:",
            height=180,
            placeholder="Paste functions, classes, or module details here...",
        )
        if st.button("Generate Documentation", key="btn_doc"):
            if not client:
                st.error("Missing API key. Set OPENAI_API_KEY or enter a session key in the sidebar.")
            elif not doc_source.strip():
                st.warning("Please paste source code or project details first.")
            else:
                with st.spinner("Generating documentation..."):
                    result, error = run_ai_task(
                        client,
                        model_name,
                        "You are a technical documentation specialist.",
                        (
                            "Generate structured technical documentation for the following input, including:\n"
                            "1. Overview\n2. Functions / Classes & Parameters\n"
                            "3. Return Values & Exceptions\n4. Example Usage\n\n"
                            f"Input:\n```\n{doc_source}\n```"
                        ),
                    )
                if error:
                    st.error(error)
                else:
                    st.markdown(result)

    # Tab 4: AI Test Case Generator
    with tab_test:
        st.subheader("AI Test Case Generator & Bug Check")
        test_source = st.text_area(
            "Paste Python source code to generate test cases:",
            height=180,
            placeholder="def add(a, b):\n    return a + b",
        )
        if st.button("Generate Unit Tests", key="btn_test"):
            if not client:
                st.error("Missing API key. Set OPENAI_API_KEY or enter a session key in the sidebar.")
            elif not test_source.strip():
                st.warning("Please paste source code first.")
            else:
                with st.spinner("Generating test cases and checking for bugs..."):
                    result, error = run_ai_task(
                        client,
                        model_name,
                        "You are a QA automation engineer specializing in Python unit testing.",
                        (
                            "For the following code:\n"
                            "1. List any potential bugs or edge-case issues.\n"
                            "2. Generate unit test cases using Python's unittest framework.\n\n"
                            f"Code:\n```\n{test_source}\n```"
                        ),
                    )
                if error:
                    st.error(error)
                else:
                    st.markdown(result)


if __name__ == "__main__":
    main()


# -----------------------------------------
# WORKING PROCEDURE:
# 1. Start the Streamlit web application and load environment variables with python-dotenv.
# 2. Configure the page layout and display a sidebar that checks OPENAI_API_KEY
#    and allows optional session-only key input and model selection.
# 3. Render four clean tabs in the user interface:
#    a. Requirement Analyzer: accepts a project description and generates SRS,
#       user stories, and technical risks.
#    b. Code Generator: accepts a language and requirement and generates commented code.
#    c. Documentation Generator: accepts source code or module info and creates structured docs.
#    d. Test Case Generator: accepts source code and generates unit tests plus bug analysis.
# 4. Validate user inputs and verify an OpenAI client is configured before each API call.
# 5. Send the prompt to the OpenAI Chat Completions API inside a loading spinner,
#    catch any API or network errors cleanly, and display the formatted result.
# -----------------------------------------
