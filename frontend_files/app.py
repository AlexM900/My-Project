import streamlit as st
import requests

BACKEND_URL = "http://localhost:7860"

st.set_page_config(
    page_title="Aurora Stays",
    page_icon="🏨",
    layout="wide",
)

st.title("🏨 Aurora Stays")
st.write("Ask a question about Aurora Stays policies.")

query = st.text_input(
    "Your question",
    placeholder="What is the cancellation policy for flexible rates?",
)

if st.button("Submit", type="primary"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        try:
            response = requests.post(
                f"{BACKEND_URL}/v1/answer",
                json={
                    "query": query,
                    "k": 6,
                    "temperature": 0.0,
                    "max_tokens": 512,
                },
                timeout=120,
            )

            if response.ok:
                result = response.json()
                st.subheader("Answer")
                st.write(result["answer"])
            else:
                st.error(f"Backend error: HTTP {response.status_code}")

        except requests.RequestException:
            st.error(
                "Unable to connect to the backend. "
                "Make sure the Docker container is running."
            )
