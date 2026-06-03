import numpy as np

from config import CS_MEASUREMENT_RATIO, SUMMATION_TOLERANCE
from src.compressed_sensing import cs_anomaly_score, reconstruction_error


def summation_check(sensor_values: list[float], reported_sum: float) -> dict:
    actual = float(np.sum(sensor_values))
    diff = abs(actual - reported_sum)
    mismatch = diff > SUMMATION_TOLERANCE * max(abs(actual), 1.0)
    return {
        "actual_sum": round(actual, 4),
        "reported_sum": round(float(reported_sum), 4),
        "difference": round(diff, 4),
        "mismatch": mismatch,
    }


def phase1_analyze(
    sensor_values: list[float],
    reported_sum: float,
    baseline_cs_error: float | None = None,
) -> dict:
    summation = summation_check(sensor_values, reported_sum)
    signal = np.asarray(sensor_values, dtype=float)
    cs_err = reconstruction_error(signal, CS_MEASUREMENT_RATIO)
    if baseline_cs_error is None:
        baseline_cs_error = cs_err
    cs_score = cs_anomaly_score(signal, baseline_cs_error, CS_MEASUREMENT_RATIO)

    clone_suspected = summation["mismatch"] or cs_score > 1.8
    return {
        "phase": 1,
        "summation": summation,
        "compressed_sensing_error": round(cs_err, 6),
        "cs_anomaly_ratio": round(cs_score, 4),
        "clone_suspected": clone_suspected,
        "action": "block_and_reconstruct" if clone_suspected else "transmit_securely",
    }
