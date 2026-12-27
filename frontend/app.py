
import streamlit as st
import httpx

API_URL = "http://127.0.0.1:8000/api"

st.set_page_config(
    page_title="Document Intelligence Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Document Intelligence Assistant")
st.write("Upload your PDF and ask questions about its contents.")

st.divider()

# PDF Upload Section
st.subheader("📤 Upload Document")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if st.button("Upload and Process", disabled=uploaded_file is None):

    with st.spinner("Uploading and processing your document..."):

        try:
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                )
            }

            response = httpx.post(
                f"{API_URL}/upload",
                files=files,
                timeout=300.0
            )

            response.raise_for_status()
            result = response.json()

            st.success(result["message"])

            st.write("**Pages:**", result["result"]["total_pages"])
            st.write("**Chunks:**", result["result"]["total_chunks"])

        except Exception as error:
            st.error(f"Upload failed: {error}")

st.divider()

# Question Answering Section
st.subheader("💬 Ask Questions")

question = st.text_input(
    "Enter your question about the document"
)

if st.button("Get Answer", disabled=not question.strip()):

    with st.spinner("Finding relevant information and generating an answer..."):

        try:
            response = httpx.post(
                f"{API_URL}/ask",
                json={"question": question},
                timeout=120.0
            )

            response.raise_for_status()
            result = response.json()

            st.markdown("### Answer")
            st.write(result["answer"])

            st.markdown("### 📚 Sources")

            for source in result["sources"]:
                with st.expander(
                    f"Page {source['page_number']}"
                ):
                    st.write(source["text"])

        except Exception as error:
            st.error(f"Could not get answer: {error}")
