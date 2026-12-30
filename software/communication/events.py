"""Small typed event structures; wire encoding is specified in docs/software/data-protocol.md."""
from dataclasses import dataclass

@dataclass(frozen=True)
class DeviceHealth:
    device_id: str
    online: bool
    battery_fraction: float | None = None
    sensor_faults: tuple[str, ...] = ()

def health_is_degraded(health: DeviceHealth) -> bool:
    return not health.online or bool(health.sensor_faults) or (
        health.battery_fraction is not None and health.battery_fraction < 0.15)
