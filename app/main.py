import streamlit as st

st.title("QA Copilot")

user_story = st.text_area("Paste your User Story", height=250)

generate = st.button("Generate Checklist")

if generate:
    st.success("Checklist generated")

if generate:

    checklist = """
- Login

- Validation

- Negative tests

- Empty field 
"""

    st.markdown(checklist)