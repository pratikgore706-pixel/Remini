"""Deterministic prompt eligibility, priority, cooldown and snooze handling."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Prompt:
    prompt_id: str
    message: str
    priority: int
    room_id: str | None = None
    min_confidence: float = 0.5
    cooldown_s: float = 300.0

class PromptManager:
    def __init__(self):
        self.last_shown: dict[str, float] = {}
        self.snoozed_until_s = 0.0

    def snooze(self, now_s: float, duration_s: float) -> None:
        self.snoozed_until_s = max(self.snoozed_until_s, now_s + max(0.0, duration_s))

    def select(self, candidates: list[Prompt], room_id: str | None, confidence: float,
               now_s: float, device_ready: bool = True) -> Prompt | None:
        if now_s < self.snoozed_until_s or not device_ready:
            return None
        eligible = [p for p in candidates
                    if (p.room_id is None or p.room_id == room_id)
                    and confidence >= p.min_confidence
                    and now_s - self.last_shown.get(p.prompt_id, float("-inf")) >= p.cooldown_s]
        return max(eligible, key=lambda p: (p.priority, p.prompt_id), default=None)

    def mark_shown(self, prompt: Prompt, now_s: float) -> None:
        self.last_shown[prompt.prompt_id] = now_s
