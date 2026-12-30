"""Normalize sensor samples while retaining validity and quality metadata."""
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class SensorSample:
    source: str
    timestamp_s: float
    values: dict[str, float]
    units: str
    valid: bool
    quality: float | None = None
    reason: str = "ok"

def normalize_sample(source: str, timestamp_s: float, values: dict[str, float], units: str,
                     now_s: float, max_age_s: float = 5.0, quality: float | None = None) -> SensorSample:
    if not source or not units:
        return SensorSample(source, timestamp_s, values, units, False, quality, "missing_metadata")
    if not math.isfinite(timestamp_s) or timestamp_s > now_s or now_s - timestamp_s > max_age_s:
        return SensorSample(source, timestamp_s, values, units, False, quality, "stale_or_invalid_time")
    if not values or any(not math.isfinite(v) for v in values.values()):
        return SensorSample(source, timestamp_s, values, units, False, quality, "invalid_values")
    if quality is not None and (not math.isfinite(quality) or not 0 <= quality <= 1):
        return SensorSample(source, timestamp_s, values, units, False, quality, "invalid_quality")
    return SensorSample(source, timestamp_s, values, units, True, quality, "ok")
