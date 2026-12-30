# Implementation roadmap

| Phase | Work | Exit evidence |
|---|---|---|
| 0. Baseline | Reconcile inventory, board revisions, supply count, hub and washroom allocation; create traceability | Approved BOM and pin/electrical review records |
| 1. Contracts | Freeze logical event schemas, IDs, freshness and fault semantics | Protocol examples and compatibility tests |
| 2. Simulation | Exercise proximity ambiguity, prompt timing, snooze, sensor failures and washroom state | Deterministic tests and scenario outputs |
| 3. Bench modules | Bring up one sensor/actuator at a time using verified pin map | Electrical measurements and module test logs |
| 4. Node firmware | Build wearable, two beacons and one combined washroom node | Reproducible builds, watchdog/fault tests, current measurements |
| 5. Integration | Implement scanner/coordinator transport and local command path | End-to-end event and failure scenario evidence |
| 6. Usability | Co-design wording and cues; evaluate accessibility and burden | Reviewed protocol, consent/governance and formative study report |
| 7. Validation research | Define population, metrics, datasets, ground truth and oversight | Preregistered or otherwise governed validation plan; no clinical claims before evidence |

## Current state

Phase 0 is incomplete because exact boards and hub are not identified. Phase 2 has an initial Python reference and small unit suite. Firmware is scaffolding only: generic PlatformIO board profiles, unset pin configuration, and selected libraries still require installation and hardware verification.

## Completion criteria for a prototype milestone

- All configured pins trace to a board revision and reviewed wiring record.
- No stale or invalid sensor data creates confident context.
- BLE ambiguity, snooze and node failure are covered by tests.
- Motor and LEDs default to bounded/off behavior on boot and fault.
- Current consumption and battery/charger behavior are measured against component documentation.
- Prompt content and sensory intensity are reviewed with intended users and care partners.
