# === Stage 17: Аномальные значения ===
# Project: TypingCoach
import statistics
from collections import Counter


ANOMALY_WINDOW = 10
ANOMALY_ZSCORE = 3.0


def _is_outlier_by_iqr(values):
    if len(values) < 4:
        return []
    ordered = sorted(values)
    n = len(ordered)
    lower = statistics.median(ordered[: n // 2])
    upper = statistics.median(ordered[(n + 1) // 2:])
    iqr = upper - lower
    if iqr == 0:
        return []
    low_limit = lower - 1.5 * iqr
    high_limit = upper + 1.5 * iqr
    outliers = [value for value in values if value < low_limit or value > high_limit]
    return outliers


def _is_outlier_by_zscore(values):
    if len(values) < ANOMALY_WINDOW:
        return []
    mean = statistics.fmean(values)
    variance = statistics.pvariance(values)
    if variance == 0:
        return []
    std = variance ** 0.5
    deviations = [
        value for value in values if abs(value - mean) > ANOMALY_ZSCORE * std
    ]
    return deviations


def _is_outlier_in_window(values):
    if len(values) < ANOMALY_WINDOW:
        return []
    outliers = []
    for i in range(ANOMALY_WINDOW, len(values)):
        window = values[i - ANOMALY_WINDOW : i]
        median = statistics.median(window)
        for value in window:
            if abs(value - median) > 2 * statistics.pstdev(window):
                outliers.append(value)
    return outliers


def _is_outlier_by_frequency(values):
    if len(values) < ANOMALY_WINDOW:
        return []
    counter = Counter(values)
    total = sum(counter.values())
    outliers = [
        value
        for value, count in counter.items()
        if count / total < 0.05
    ]
    return outliers


def detect_anomalies(values):
    detected = []
    for detector in (
        _is_outlier_by_iqr,
        _is_outlier_by_zscore,
        _is_outlier_in_window,
        _is_outlier_by_frequency,
    ):
        try:
            found = detector(values)
        except statistics.StatisticsError:
            found = []
        detected.extend(found)
    cleaned = [value for value, _ in Counter(detected).items()]
    return cleaned
