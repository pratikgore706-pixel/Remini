"""Coarse BLE room proximity estimation with explicit ambiguity."""
from collections import defaultdict
from dataclasses import dataclass
from statistics import median

@dataclass(frozen=True)
class Observation:
    beacon_id: str
    rssi_dbm: float
    observed_at_s: float

@dataclass(frozen=True)
class RoomEstimate:
    room_id: str | None
    confidence: float
    scores: dict[str, float]
    reason: str

def estimate_room(observations: list[Observation], now_s: float, freshness_s: float = 8.0,
                  min_samples: int = 2, min_margin_db: float = 5.0) -> RoomEstimate:
    """Return coarse nearest-beacon evidence; scores are heuristic, not probabilities."""
    grouped: dict[str, list[float]] = defaultdict(list)
    for item in observations:
        if (item.beacon_id and item.rssi_dbm == item.rssi_dbm and item.rssi_dbm <= 0
                and 0 <= now_s - item.observed_at_s <= freshness_s):
            grouped[item.beacon_id].append(item.rssi_dbm)
    if not grouped:
        return RoomEstimate(None, 0.0, {}, "no_fresh_observations")
    med = {room: median(vals) for room, vals in grouped.items() if len(vals) >= min_samples}
    if not med:
        return RoomEstimate(None, 0.0, {}, "insufficient_samples")
    ordered = sorted(med.items(), key=lambda pair: pair[1], reverse=True)
    scores = {room: float(value) for room, value in med.items()}
    margin = ordered[0][1] - ordered[1][1] if len(ordered) > 1 else 99.0
    confidence = max(0.0, min(1.0, margin / 20.0))
    if margin < min_margin_db:
        return RoomEstimate(None, confidence, scores, "ambiguous_rssi")
    return RoomEstimate(ordered[0][0], confidence, scores, "dominant_recent_beacon")
