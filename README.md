# Remini engineering repository

Remini is an assistive home-care engineering prototype for contextual reminders and household wayfinding support for people living with Alzheimer's disease. It is a research and prototyping system, not a medical device.

## Start here

- [System architecture](architecture.md)
- [Implementation roadmap](docs/implementation-roadmap.md)
- [Electrical requirements](docs/hardware/electrical-requirements.md)
- [Software data protocol](docs/software/data-protocol.md)
- [Research reading list](docs/research/reading-list.md)
- [Indoor positioning limitations](docs/research/indoor-positioning.md)
- [Activity recognition methodology](docs/research/activity-recognition.md)
- [Dementia-inclusive design](docs/research/dementia-inclusive-design.md)

## Repository map

| Path | Responsibility |
|---|---|
| `architecture.md` | System, hardware, software, data flow, workflows, risks, and decisions |
| `assets/` | Supplied component inventory and circuit sheets |
| `firmware/` | Four ESP32 firmware targets, with shared hardware modules per target |
| `software/` | Hardware-independent Python reference implementation and tests |
| `simulation/` | Deterministic sample scenarios and sensor streams |
| `docs/` | Engineering, protocol, research, and implementation documentation |
| `research/`, `hardware/`, `diagrams/` | Reserved project areas for future source notes, hardware records, and diagrams |

## Run software unit tests

Python 3.10 or newer is recommended. The core reference implementation uses only the standard library.

```powershell
python -m unittest discover -s software/tests -v
```

See each firmware `README.md` for toolchain and hardware dependency notes. GPIO values are deliberately unassigned pending confirmation against the exact board revisions and wiring.

## Status

This repository contains an initial engineering baseline. Hardware-specific firmware has not been compiled or validated on physical boards. BLE proximity is coarse contextual evidence; motion and optical sensing are experimental and are not clinically validated.
