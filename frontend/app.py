import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="📘",
    layout="wide"
)

st.title("📘 Enterprise Knowledge Assistant")

st.write(
    "Ask questions from the indexed KnowledgeBase documents."
)

question = st.text_area(
    "Enter your question",
    value="What does the security policy say about access control?",
    height=120
)

if st.button("Ask Assistant"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Searching documents and asking Claude..."):
            response = requests.post(
                f"{API_URL}/ask",
                json={
                    "question": question
                },
                timeout=120
            )

        if response.status_code == 200:
            data = response.json()

            st.subheader("Answer")
            st.write(data["answer"])

            st.subheader("Sources")
            for source in data["sources"]:
                st.write(f"- {source}")
        else:
            st.error("API request failed.")
            st.write(response.text)