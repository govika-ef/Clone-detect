import os
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from scipy.sparse import hstack
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from config import MODEL_DIR, RF_MODEL_PATH, VECTORIZER_PATH
from src.nlp_features import build_vectorizer, fit_texts_to_features, texts_to_features


def _ensure_model_dir():
    Path(MODEL_DIR).mkdir(parents=True, exist_ok=True)


def _synthetic_dataset(n: int = 400) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    rows = []
    templates_legit = [
        "user {u} authenticated device {d} normal telemetry",
        "scheduled sync from node {d} within expected range",
        "sensor batch validated checksum ok for session {u}",
    ]
    templates_clone = [
        "duplicate identity {u} replayed credentials from clone {d}",
        "summation mismatch injected false reading on node {d}",
        "unauthorized clone mirrored device {d} spoofing user {u}",
    ]
    for i in range(n):
        is_clone = int(i % 5 == 0)
        u, d = rng.integers(100, 999, size=2)
        tpl = rng.choice(templates_clone if is_clone else templates_legit)
        log_text = tpl.format(u=u, d=d)
        base = rng.normal(50, 8, size=6)
        if is_clone:
            base += rng.normal(12, 4, size=6)
            reported_sum = float(np.sum(base) + rng.normal(15, 3))
        else:
            reported_sum = float(np.sum(base) + rng.normal(0, 0.02))
        rows.append(
            {
                "sensor_1": base[0],
                "sensor_2": base[1],
                "sensor_3": base[2],
                "sensor_4": base[3],
                "sensor_5": base[4],
                "sensor_6": base[5],
                "reported_sum": reported_sum,
                "log_text": log_text,
                "label": is_clone,
            }
        )
    return pd.DataFrame(rows)


def train_models(force: bool = False) -> dict:
    _ensure_model_dir()
    if not force and os.path.isfile(RF_MODEL_PATH) and os.path.isfile(VECTORIZER_PATH):
        return {"status": "cached", "model_path": RF_MODEL_PATH}

    df = _synthetic_dataset(500)
    numeric = df[
        ["sensor_1", "sensor_2", "sensor_3", "sensor_4", "sensor_5", "sensor_6", "reported_sum"]
    ].values
    actual_sum = df[["sensor_1", "sensor_2", "sensor_3", "sensor_4", "sensor_5", "sensor_6"]].sum(
        axis=1
    ).values.reshape(-1, 1)
    numeric = np.hstack([numeric, actual_sum])

    vectorizer = build_vectorizer()
    text_x = fit_texts_to_features(vectorizer, df["log_text"])
    x = hstack([numeric, text_x])
    y = df["label"].values

    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)
    clf = RandomForestClassifier(n_estimators=120, max_depth=12, random_state=42, n_jobs=-1)
    clf.fit(x_train, y_train)
    preds = clf.predict(x_test)
    acc = accuracy_score(y_test, preds)

    joblib.dump(clf, RF_MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)
    return {"status": "trained", "accuracy": round(float(acc), 4), "samples": len(df)}


def phase2_classify(sensor_values: list[float], reported_sum: float, log_text: str) -> dict:
    train_models()
    clf = joblib.load(RF_MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    numeric = np.array(sensor_values + [reported_sum, sum(sensor_values)], dtype=float).reshape(1, -1)
    text_x = texts_to_features(vectorizer, [log_text])
    x = hstack([numeric, text_x])

    pred = int(clf.predict(x)[0])
    proba = clf.predict_proba(x)[0]
    confidence = float(max(proba))

    return {
        "phase": 2,
        "prediction": "malicious_clone" if pred == 1 else "legitimate",
        "clone_probability": round(float(proba[1]), 4),
        "confidence": round(confidence, 4),
        "secure_path": "reconstructed" if pred == 1 else "original",
        "blocked": pred == 1,
    }
