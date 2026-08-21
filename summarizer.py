"""Summarize PDF text with a Hugging Face summarization model."""

from __future__ import annotations

import os
import re
from io import BytesIO

import torch
from pypdf import PdfReader
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

MODEL_ID = "sshleifer/distilbart-cnn-12-6"
CHUNK_WORDS = 700

_tokenizer = None
_model = None


def load_hf_token() -> str:
    token = os.getenv("HF_TOKEN") or os.getenv("HUGGINGFACE_HUB_TOKEN")
    if not token:
        raise ValueError(
            "Missing HF_TOKEN. Add it to a local .env file and do not commit that file."
        )
    return token


def extract_pdf_text(file_bytes: bytes) -> str:
    reader = PdfReader(BytesIO(file_bytes))
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)
    combined = "\n".join(pages)
    combined = re.sub(r"[ \t]+", " ", combined)
    combined = re.sub(r"\n{3,}", "\n\n", combined)
    return combined.strip()


def _word_list(text: str) -> list[str]:
    return text.split()


def _join_words(words: list[str]) -> str:
    return " ".join(words)


def chunk_text(text: str, chunk_words: int = CHUNK_WORDS) -> list[str]:
    words = _word_list(text)
    if not words:
        return []
    return [_join_words(words[i : i + chunk_words]) for i in range(0, len(words), chunk_words)]


def _length_params(target_words: int) -> tuple[int, int]:
    min_length = max(8, int(target_words * 0.7))
    max_length = max(min_length + 8, int(target_words * 1.4))
    max_length = min(max_length, 256)
    min_length = min(min_length, max_length - 1)
    return min_length, max_length


def get_model(token: str | None = None):
    global _tokenizer, _model
    if _model is None or _tokenizer is None:
        auth = token or load_hf_token()
        _tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, token=auth)
        _model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_ID, token=auth)
        _model.eval()
    return _tokenizer, _model


def _summarize_once(text: str, target_words: int, token: str | None = None) -> str:
    min_length, max_length = _length_params(target_words)
    tokenizer, model = get_model(token)
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=1024,
    )
    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            min_length=min_length,
            max_length=max_length,
            num_beams=4,
            length_penalty=2.0,
            early_stopping=True,
        )
    return tokenizer.decode(output_ids[0], skip_special_tokens=True).strip()


def trim_to_word_count(text: str, target_words: int) -> str:
    words = _word_list(text)
    if len(words) <= target_words:
        return _join_words(words)
    return _join_words(words[:target_words])


def summarize_text(text: str, target_words: int, token: str | None = None) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("No text could be extracted from the PDF.")
    if target_words < 1:
        raise ValueError("Summary word count must be at least 1.")

    chunks = chunk_text(cleaned)
    per_chunk = max(40, target_words if len(chunks) == 1 else max(40, target_words // 2))
    partials = [_summarize_once(chunk, per_chunk, token) for chunk in chunks]
    combined = " ".join(partials).strip()
    if len(chunks) > 1 and len(_word_list(combined)) > target_words:
        combined = _summarize_once(combined, target_words, token)
    return trim_to_word_count(combined, target_words)
