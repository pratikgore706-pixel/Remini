"""Window features for exploration; these are not validated activity classifiers."""
from dataclasses import dataclass
import math
from statistics import mean, pvariance

@dataclass(frozen=True)
class ImuVector:
    ax_g: float
    ay_g: float
    az_g: float
    gx_dps: float
    gy_dps: float
    gz_dps: float

def extract_features(samples: list[ImuVector]) -> dict[str, float]:
    if not samples:
        raise ValueError("at least one sample is required")
    accel = [math.sqrt(s.ax_g**2 + s.ay_g**2 + s.az_g**2) for s in samples]
    gyro = [math.sqrt(s.gx_dps**2 + s.gy_dps**2 + s.gz_dps**2) for s in samples]
    return {"accel_magnitude_mean_g": mean(accel),
            "accel_magnitude_variance_g2": pvariance(accel),
            "gyro_magnitude_mean_dps": mean(gyro),
            "sample_count": float(len(samples))}

def heuristic_activity(features: dict[str, float], motion_threshold_g2: float = 0.015) -> str:
    """Simple transparent baseline. Must not be used as a fall detector."""
    return "moving" if features["accel_magnitude_variance_g2"] >= motion_threshold_g2 else "low_motion"
