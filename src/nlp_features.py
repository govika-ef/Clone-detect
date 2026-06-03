import re
from typing import Iterable

from sklearn.feature_extraction.text import TfidfVectorizer


def normalize_log_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text


def build_vectorizer() -> TfidfVectorizer:
    return TfidfVectorizer(
        max_features=256,
        ngram_range=(1, 2),
        stop_words="english",
        sublinear_tf=True,
    )


def _clean_texts(texts: Iterable[str]) -> list[str]:
    return [normalize_log_text(t) for t in texts]


def fit_texts_to_features(vectorizer: TfidfVectorizer, texts: Iterable[str]):
    """Fit TF-IDF on training corpus and return the feature matrix."""
    return vectorizer.fit_transform(_clean_texts(texts))


def texts_to_features(vectorizer: TfidfVectorizer, texts: Iterable[str]):
    """Transform new texts with an already-fitted vectorizer."""
    return vectorizer.transform(_clean_texts(texts))
