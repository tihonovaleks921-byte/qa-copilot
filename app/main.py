import streamlit as st

from app.services.checklist_service import generate_checklist


st.title("QA Copilot")

user_story = st.text_area(
    "Paste your User Story",
    height=250,
    placeholder="""As a customer,
I want to reset my password,
So that I can regain access to my account.""",
)

generate = st.button("Generate Checklist")

if generate:
    try:
        checklist = generate_checklist(user_story)
    except ValueError as error:
        st.error(str(error))
    else:
        st.success("Checklist generated")
        st.subheader("Generated Checklist")
        st.markdown(checklist)


def has_text(text: str) -> bool:
    """Return True when text contains non-whitespace characters."""