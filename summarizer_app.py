"""Streamlit UI to summarize an uploaded PDF with a Hugging Face model."""

from dotenv import load_dotenv
import streamlit as st

from summarizer import extract_pdf_text, summarize_text

load_dotenv()

st.set_page_config(page_title="PDF Summarizer", page_icon="📄")
st.title("PDF Text Summarizer")
st.write(
    "Upload a PDF, choose how many words you want in the summary, "
    "then generate and download the result. Uses the Hugging Face "
    "`sshleifer/distilbart-cnn-12-6` Hugging Face model."
)

uploaded = st.file_uploader("Upload a PDF file", type=["pdf"])
target_words = st.number_input(
    "How many words should the summary have?",
    min_value=20,
    max_value=800,
    value=120,
    step=10,
)

if st.button("Summarize", type="primary"):
    if uploaded is None:
        st.warning("Please upload a PDF file.")
    else:
        with st.spinner("Extracting text and generating the summary..."):
            try:
                pdf_text = extract_pdf_text(uploaded.getvalue())
                summary = summarize_text(pdf_text, int(target_words))
            except Exception as exc:
                st.error(str(exc))
            else:
                st.session_state["summary"] = summary
                st.session_state["summary_name"] = f"{uploaded.name.rsplit('.', 1)[0]}_summary.txt"

if st.session_state.get("summary"):
    st.subheader("Summary")
    st.write(st.session_state["summary"])
    word_count = len(st.session_state["summary"].split())
    st.caption(f"{word_count} words")
    st.download_button(
        label="Download summary",
        data=st.session_state["summary"],
        file_name=st.session_state.get("summary_name", "summary.txt"),
        mime="text/plain",
    )
