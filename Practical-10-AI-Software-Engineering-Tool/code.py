# Practical 10: Mini Project - AI-Assisted Software Engineering Tool (Streamlit)

import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

st.set_page_config(page_title="AI Software Engineering Tool", layout="wide")
st.title("AI-Assisted Software Engineering Tool")

# Read API key from environment variable (with optional session fallback in sidebar)
api_key = os.getenv("OPENAI_API_KEY", "").strip()
with st.sidebar:
    st.header("Settings")
    session_key = st.text_input("OpenAI API Key (optional if set in env)", type="password")
    model = st.selectbox("Model", ["gpt-4o-mini", "gpt-4o"])
    active_key = session_key.strip() or api_key
    if active_key:
        st.success("API key ready")
    else:
        st.warning("Set OPENAI_API_KEY or enter a key above.")


def ask_ai(prompt):
    if not active_key:
        st.error("Missing API key. Set OPENAI_API_KEY or enter one in the sidebar.")
        return None
    try:
        client = OpenAI(api_key=active_key)
        res = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
        )
        return res.choices[0].message.content
    except Exception as error:
        st.error(f"API Error: {error}")
        return None


tab1, tab2, tab3, tab4 = st.tabs([
    "Requirement Analyzer",
    "Code Generator",
    "Documentation Generator",
    "Test Case Generator",
])

with tab1:
    req_text = st.text_area("Enter project idea:")
    if st.button("Analyze Requirements"):
        if req_text.strip():
            with st.spinner("Analyzing..."):
                out = ask_ai(f"Generate SRS (Functional, Non-Functional Requirements, and User Stories) for:\n{req_text}")
            if out:
                st.markdown(out)
        else:
            st.warning("Please enter a project idea.")

with tab2:
    lang = st.selectbox("Language", ["Python", "Java", "C++", "JavaScript"])
    code_req = st.text_area("Enter programming requirement:")
    if st.button("Generate Code"):
        if code_req.strip():
            with st.spinner("Generating code..."):
                out = ask_ai(f"Write clean, commented {lang} code and brief explanation for:\n{code_req}")
            if out:
                st.markdown(out)
        else:
            st.warning("Please enter a programming requirement.")

with tab3:
    doc_code = st.text_area("Paste source code or module info:")
    if st.button("Generate Documentation"):
        if doc_code.strip():
            with st.spinner("Generating documentation..."):
                out = ask_ai(f"Generate technical documentation (overview, functions, usage) for:\n{doc_code}")
            if out:
                st.markdown(out)
        else:
            st.warning("Please paste source code or details.")

with tab4:
    test_code = st.text_area("Paste Python source code:")
    if st.button("Generate Unit Tests"):
        if test_code.strip():
            with st.spinner("Generating unit tests..."):
                out = ask_ai(f"Detect potential bugs and generate Python unittest cases for:\n{test_code}")
            if out:
                st.markdown(out)
        else:
            st.warning("Please paste source code.")


# -----------------------------------------
# WORKING PROCEDURE:
# 1. Start the Streamlit app and load OPENAI_API_KEY from environment variables.
# 2. Configure the page title and sidebar settings (API key status and model selection).
# 3. Create four tabs: Requirement Analyzer, Code Generator, Documentation Generator, and Test Case Generator.
# 4. Accept user input in each tab and validate that the input is not empty.
# 5. Construct a task-specific prompt and send it to the OpenAI Chat Completions API.
# 6. Catch and display any API or configuration errors clearly in the UI.
# 7. Render the AI-generated output cleanly using Streamlit markdown.
# -----------------------------------------
