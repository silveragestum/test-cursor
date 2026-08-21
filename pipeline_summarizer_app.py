"""Streamlit UI: upload a PDF, summarize with a local Hugging Face pipeline."""

import streamlit as st

from pipeline_summarizer import MODEL_ID, extract_pdf_text, load_summarizer, summarize_text

st.set_page_config(page_title="Pipeline PDF Summarizer", page_icon="📄")
st.title("PDF Summarizer (Hugging Face pipeline)")
st.write(
    "Upload a PDF. The app uses `transformers.pipeline(\"summarization\")` and "
    f"downloads **{MODEL_ID}** to your PC on first run "
    "(Hugging Face cache: `~/.cache/huggingface/hub`)."
)

@st.cache_resource
def cached_summarizer():
    return load_summarizer()


uploaded = st.file_uploader("Upload a PDF file", type=["pdf"])
max_length = st.slider("Summary max length (tokens)", min_value=30, max_value=250, value=130)
min_length = st.slider("Summary min length (tokens)", min_value=10, max_value=120, value=30)

if min_length >= max_length:
    st.warning("Min length must be smaller than max length.")

if st.button("Summarize", type="primary", disabled=min_length >= max_length):
    if uploaded is None:
        st.warning("Please upload a PDF file.")
    else:
        with st.spinner("Loading the local model (downloads once) and summarizing..."):
            try:
                cached_summarizer()
                pdf_text = extract_pdf_text(uploaded.getvalue())
                summary = summarize_text(
                    pdf_text,
                    max_length=int(max_length),
                    min_length=int(min_length),
                )
            except Exception as exc:
                st.error(str(exc))
            else:
                st.session_state["pipeline_summary"] = summary
                st.session_state["pipeline_summary_name"] = (
                    f"{uploaded.name.rsplit('.', 1)[0]}_summary.txt"
                )

if st.session_state.get("pipeline_summary"):
    st.subheader("Summary")
    st.write(st.session_state["pipeline_summary"])
    st.download_button(
        label="Download summary",
        data=st.session_state["pipeline_summary"],
        file_name=st.session_state.get("pipeline_summary_name", "summary.txt"),
        mime="text/plain",
    )
