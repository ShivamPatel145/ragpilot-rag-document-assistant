import os
import streamlit as st
import utils

st.set_page_config(page_title="RAG", page_icon="🧠", layout="wide")
st.title("RAG Document Assistant")
st.caption("URL and PDF question answering with Gemini")

tab_url, tab_pdf = st.tabs(["URL", "PDF"])

with tab_url:
    st.subheader("URL RAG")
    with st.form("url_form"):
        target_url = st.text_input(
            "URL",
            placeholder="https://en.wikipedia.org/wiki/Large_language_model",
        )
        prompt = st.text_input("Prompt", placeholder="What is the LLM?", key="url_prompt")
        submit_url = st.form_submit_button("Run")

    if submit_url:
        if not target_url or not prompt:
            st.warning("Please enter both a URL and a prompt.")
        else:
            col_rag, col_normal = st.columns(2)
            with col_rag:
                with st.spinner("Processing..."):
                    st.success("Response: Answering with RAG...")
                    response = utils.rag_with_url(target_url, prompt)
                    with st.expander("RAG response", expanded=True):
                        st.markdown(response)
            with col_normal:
                with st.spinner("Processing..."):
                    st.info("Response: Answering without RAG...")
                    response = utils.ask_gemini(prompt)
                    with st.expander("Direct response", expanded=True):
                        st.markdown(response)

with tab_pdf:
    st.subheader("PDF RAG")
    with st.form("pdf_form"):
        selected_file = st.file_uploader("PDF File", type=["pdf"])
        prompt = st.text_input("Prompt", key="pdf_prompt")
        submit_pdf = st.form_submit_button("Run")

    if submit_pdf:
        if selected_file is None:
            st.warning("Please upload a PDF file before submitting.")
        elif not prompt:
            st.warning("Please enter a prompt.")
        else:
            os.makedirs("data", exist_ok=True)
            file_path = os.path.join("data", selected_file.name)
            with open(file_path, "wb") as f:
                f.write(selected_file.getbuffer())

            col_rag, col_normal = st.columns(2)
            with col_rag:
                with st.spinner("Processing..."):
                    st.success("Response: Answering with RAG...")
                    response, relevant_documents = utils.rag_with_pdf(
                        file_path=file_path,
                        prompt=prompt,
                    )
                    with st.expander("RAG response", expanded=True):
                        st.markdown(response)
                    docs_text = "\n\n---\n\n".join(
                        [doc.page_content for doc in relevant_documents]
                    )
                    with st.expander("Retrieved documents"):
                        st.text_area("Documents", docs_text, height=240)

            with col_normal:
                with st.spinner("Processing..."):
                    st.info("Response: Answering without RAG...")
                    response = utils.ask_gemini(prompt)
                    with st.expander("Direct response", expanded=True):
                        st.markdown(response)
            