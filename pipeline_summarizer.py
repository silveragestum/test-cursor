"""PDF summarization with Hugging Face transformers.pipeline (local model)."""

from __future__ import annotations

import re
from io import BytesIO

from pypdf import PdfReader
from transformers import pipeline

# Summarization checkpoint. First run downloads it to the Hugging Face cache
# on this PC (~/.cache/huggingface/hub). Swap to facebook/bart-large-cnn for the
# classic CNN/DailyMail model (larger download).
MODEL_ID = "sshleifer/distilbart-cnn-12-6"
CHUNK_WORDS = 700

_pipeline = None


def extract_pdf_text(file_bytes: bytes) -> str:
    reader = PdfReader(BytesIO(file_bytes))
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    combined = "\n".join(pages)
    combined = re.sub(r"[ \t]+", " ", combined)
    combined = re.sub(r"\n{3,}", "\n\n", combined)
    return combined.strip()


def chunk_text(text: str, chunk_words: int = CHUNK_WORDS) -> list[str]:
    words = text.split()
    if not words:
        return []
    return [" ".join(words[i : i + chunk_words]) for i in range(0, len(words), chunk_words)]


def load_summarizer():
    """Load (and download if needed) the local summarization pipeline."""
    global _pipeline
    if _pipeline is None:
        _pipeline = pipeline(
            "summarization",
            model=MODEL_ID,
            tokenizer=MODEL_ID,
        )
    return _pipeline


def summarize_text(text: str, max_length: int = 130, min_length: int = 30) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("No text could be extracted from the PDF.")

    summarizer = load_summarizer()
    parts = []
    for chunk in chunk_text(cleaned):
        outputs = summarizer(
            chunk,
            max_length=max_length,
            min_length=min_length,
            do_sample=False,
            truncation=True,
        )
        parts.append(outputs[0]["summary_text"].strip())

    combined = " ".join(parts).strip()
    if len(parts) > 1:
        outputs = summarizer(
            combined,
            max_length=max_length,
            min_length=min_length,
            do_sample=False,
            truncation=True,
        )
        combined = outputs[0]["summary_text"].strip()
    return combined
