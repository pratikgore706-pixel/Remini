"""Small context state model; unknown signals remain unknown."""
from dataclasses import dataclass

@dataclass
class ContextState:
    room_id: str | None = None
    room_confidence: float = 0.0
    activity: str = "unknown"
    updated_at_s: float = 0.0
    device_healthy: bool = True

def update_room(state: ContextState, room_id: str | None, confidence: float, now_s: float) -> ContextState:
    state.room_id, state.room_confidence, state.updated_at_s = room_id, max(0.0, min(1.0, confidence)), now_s
    return state
