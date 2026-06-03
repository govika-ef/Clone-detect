import json
import os
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from src.phase1_summation_cs import phase1_analyze
from src.phase2_rf_nlp import phase2_classify, train_models

app = Flask(__name__)
SAMPLES_PATH = Path(__file__).parent / "data" / "samples.json"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "framework": "clone-attack-detection"})


@app.route("/api/samples")
def list_samples():
    if not SAMPLES_PATH.is_file():
        return jsonify({"samples": []})
    with open(SAMPLES_PATH, encoding="utf-8") as f:
        return jsonify({"samples": json.load(f)})


@app.route("/api/train", methods=["POST"])
def train():
    result = train_models(force=request.json.get("force", False) if request.is_json else False)
    return jsonify(result)


@app.route("/api/detect", methods=["POST"])
def detect():
    payload = request.get_json(force=True, silent=True) or {}
    sensor_values = payload.get("sensor_values", [])
    reported_sum = payload.get("reported_sum")
    log_text = payload.get("log_text", "")

    if not sensor_values or reported_sum is None:
        return jsonify({"error": "sensor_values and reported_sum are required"}), 400

    try:
        sensor_values = [float(v) for v in sensor_values]
        reported_sum = float(reported_sum)
    except (TypeError, ValueError):
        return jsonify({"error": "invalid numeric input"}), 400

    phase1 = phase1_analyze(sensor_values, reported_sum)
    response = {"phase1": phase1}

    if phase1["clone_suspected"]:
        response["phase2"] = phase2_classify(sensor_values, reported_sum, log_text)
    else:
        response["phase2"] = {
            "skipped": True,
            "reason": "No clone indicators in phase 1",
        }

    response["final_verdict"] = (
        response["phase2"].get("prediction", "legitimate")
        if not response["phase2"].get("skipped")
        else "legitimate"
    )
    return jsonify(response)


# Train / load models when the app starts (local + Render/gunicorn)
train_models()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
