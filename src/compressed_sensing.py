import numpy as np


def random_projection_matrix(signal_len: int, n_measurements: int, seed: int = 42) -> np.ndarray:
    rng = np.random.default_rng(seed)
    phi = rng.standard_normal((n_measurements, signal_len)) / np.sqrt(n_measurements)
    return phi


def compress(signal: np.ndarray, measurement_ratio: float = 0.35) -> tuple[np.ndarray, np.ndarray]:
    signal = np.asarray(signal, dtype=float).ravel()
    n = len(signal)
    m = max(2, int(n * measurement_ratio))
    phi = random_projection_matrix(n, m)
    y = phi @ signal
    return y, phi


def reconstruction_error(signal: np.ndarray, measurement_ratio: float = 0.35) -> float:
    """Lightweight anomaly score: error after pseudo-inverse reconstruction."""
    y, phi = compress(signal, measurement_ratio)
    reconstructed, _, _, _ = np.linalg.lstsq(phi, y, rcond=None)
    return float(np.linalg.norm(signal - reconstructed) / (np.linalg.norm(signal) + 1e-9))


def cs_anomaly_score(signal: np.ndarray, baseline_error: float, measurement_ratio: float = 0.35) -> float:
    err = reconstruction_error(signal, measurement_ratio)
    return err / (baseline_error + 1e-9)
