import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")

SUMMATION_TOLERANCE = 0.05
CS_MEASUREMENT_RATIO = 0.35
RF_MODEL_PATH = os.path.join(MODEL_DIR, "random_forest.joblib")
VECTORIZER_PATH = os.path.join(MODEL_DIR, "tfidf_vectorizer.joblib")
