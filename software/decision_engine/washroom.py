"""Washroom arrival cue logic; no emergency inference."""
from dataclasses import dataclass

@dataclass
class WashroomDecision:
    light_on: bool = False
    stable_count: int = 0

def update_washroom(state: WashroomDecision, distance_mm: int | None, valid: bool,
                    enter_mm: int, leave_mm: int, confirm_samples: int = 3) -> WashroomDecision:
    if not valid or distance_mm is None or distance_mm < 0:
        return state
    if not state.light_on:
        state.stable_count = state.stable_count + 1 if distance_mm <= enter_mm else 0
        if state.stable_count >= confirm_samples:
            state.light_on, state.stable_count = True, 0
    else:
        state.stable_count = state.stable_count + 1 if distance_mm >= leave_mm else 0
        if state.stable_count >= confirm_samples:
            state.light_on, state.stable_count = False, 0
    return state
