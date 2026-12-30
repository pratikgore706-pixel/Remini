# Remini System Architecture

**Document status:** Initial engineering baseline · **Revision:** 0.1 · **Scope:** Supplied inventory and proposed prototype software

## 1. Project overview and objectives

Remini is an assistive home-care prototype intended to offer low-burden, context-sensitive prompts through a wearable and simple environmental cues. The system combines a wearable ESP32-S3-Zero, three ESP32-C3 home nodes, motion and optical sensor modules, BLE observations, and a washroom doorway light. It is not a medical device and must not be used to diagnose, monitor, or treat a condition.

Engineering objectives are: (a) provide calm, dismissible prompts; (b) combine multiple weak context signals without treating any one as ground truth; (c) continue safe local operation through network failures; (d) make data flow and uncertainty explicit; and (e) support reproducible testing before human use.

### 1.1 Capability status

| Capability | Status in this repository | Evidence / boundary |
|---|---|---|
| Hardware baseline | Supplied | Component list and two circuit sheets in `assets/` |
| Python context/rule reference | Implemented as initial code | Hardware independent; unit tests included |
| ESP32 firmware modules | Initial scaffold | Requires configured pins, library installation, and board testing |
| BLE room estimate | Proposed algorithm + reference implementation | RSSI is a noisy proximity feature, not precise location |
| Motion activity features | Proposed baseline | Features are not validated activity or fall classifiers |
| Optical pulse/SpO2 values | Sensor integration placeholder | No clinical interpretation or diagnostic claim |
| Washroom arrival lighting | Proposed local workflow | One washroom controller assumption; commissioning required |
| Clinical effectiveness / fall detection | Future research | No clinical validation has been performed |

## 2. System architecture

The intended architecture is edge-first. Sensor acquisition and immediate actuator control remain on the wearable or room node. A home hub is referenced in the supplied node sheet as “Tab5 hub”, but its model, software, interface, and data role are not in the inventory. Until resolved, the Python context engine represents the logical coordinator and is not a deployable hub service.

```mermaid
flowchart LR
  subgraph Wearable[Wearable ESP32-S3-Zero]
    IMU[MPU6050]
    PPG[MAX30102]
    UI[SSD1306 + snooze + vibration]
    WBLE[BLE advertiser / observer]
    WAPP[Acquisition and local prompt controller]
    IMU --> WAPP
    PPG --> WAPP
    WAPP --> UI
    WAPP <--> WBLE
  end
  subgraph Rooms[Home ESP32-C3 nodes]
    BED[Bedroom beacon]
    HALL[Hallway beacon]
    WASH[Washroom node: beacon + VL53L1X + WS2812B]
  end
  BED -. BLE advertisement .-> WBLE
  HALL -. BLE advertisement .-> WBLE
  WASH -. BLE advertisement .-> WBLE
  WBLE -. observations / events .-> Hub[Logical context and decision service]
  Hub --> Policy[Context estimator + rule engine + prompt manager]
  Policy -. prompt command, if transport implemented .-> WBLE
  WASH --> Local[Local doorway arrival / lighting state machine]
```

**Implemented:** Python reference modules, schemas, tests, and firmware scaffolds. **Proposed:** deployable hub and bidirectional wearable-to-hub BLE GATT transport. **Future research:** user-specific adaptation, validated activity recognition, and evaluation with appropriate oversight.

## 3. Overall hardware architecture

The inventory names three C3 boards: bedroom, hallway, and washroom. The washroom circuit sheet places the VL53L1X and LED strip with one ESP32-C3 SuperMini. This document allocates the third C3 to that combined washroom node. This is an explicit allocation assumption; it does not create a fourth physical controller.

```mermaid
flowchart TB
  LiPo[Protected 3.7 V 500 mAh LiPo] --> Charge[TP4056 + DW01 board]
  Charge --> Switch[SW1 battery / USB isolation]
  Switch --> S3[ESP32-S3-Zero]
  S3 --- I2C[I2C bus: MPU6050, MAX30102, SSD1306]
  S3 --- UI[GPIO candidates shown in supplied sheet: motor, snooze, IMU INT, battery divider]
  USB1[5 V 1 A adapter] --> C3a[Bedroom C3 beacon]
  USB2[5 V 1 A adapter] --> C3b[Hallway C3 beacon]
  PS1[5 V 3 A adapter] --> Fuse[2.5 A fuse / 5 V rail]
  Fuse --> C3c[Washroom C3 node]
  C3c --- VL[VL53L1X doorway distance sensor]
  C3c --> Shift[74AHCT125]
  Shift --> Strip[WS2812B 30 LED strip]
```

The supplied sheets are the primary visual baseline. They are not manufacturing-release schematics; verify component variants, supply behavior, connector pin order, and electrical margins before assembly.

![Supplied wearable health band circuit sheet](assets/Sheet1_Health_Band.png)

*Figure 1. Supplied wearable circuit sheet. The sheet labels signal candidates; exact board revision and electrical compatibility remain to be verified.*

![Supplied home nodes circuit sheet](assets/Sheet2_Home_Nodes.png)

*Figure 2. Supplied home-node circuit sheet. Washroom distance sensing and strip control are shown on the same C3.*

## 4. Wearable health band architecture

The band controller is the Waveshare ESP32-S3-Zero. Its I²C bus is shown connected to MPU6050 (address 0x68), MAX30102 (0x57), and SSD1306 OLED (0x3C); module addresses and pull-ups must be checked on the actual boards. The supplied sheet labels GPIO1/2 for SCL/SDA, GPIO12 for MPU interrupt, GPIO13 for a transistor-driven motor, GPIO10 for snooze, and GPIO7 for a divided battery measurement. Treat these as drawing-derived candidates only. Firmware defaults to “unassigned” and requires a reviewed board configuration before enabling I/O.

The motor path uses a 2N2222 low-side switch, base resistor and pull-down, with a flyback diode across the motor. Do not drive the motor directly from a GPIO. The MAX30102 breakout's regulator and I²C pull-up topology must be checked; the bare sensor's rails do not imply that every breakout accepts 3.3 V at VCC.

## 5. Bedroom and hallway BLE beacon architecture

Each beacon is an ESP32-C3 SuperMini powered by its own 5 V USB adapter per the drawing. The initial firmware advertises a stable, non-personal room identifier and a protocol version. It should avoid embedding patient identity. The wearable or a future coordinator may scan these advertisements and collect timestamped RSSI observations. Beacon placement and transmit power are commissioning parameters, not room guarantees.

## 6. Washroom doorway assistance architecture

The allocated washroom C3 runs two independent functions: (1) BLE beaconing for coarse context, and (2) local doorway approach sensing and LED strip control. The VL53L1X is shown at I²C address 0x29 with XSHUT wired to a C3 pin; no GPIO assignment is accepted until board configuration is verified. The 30-LED, 5 V WS2812B strip receives data through a 74AHCT125, with 330 Ω series resistance and bulk capacitance as drawn. A 2.5 A fuse is shown in the 5 V feed.

Distance readings should require valid status and temporal confirmation before changing lighting. Missing or out-of-range sensor data must not cause repeated flashing or an unsafe transition. The light is an environmental cue, not an emergency alarm. The node must support a configured low-brightness startup and bounded LED output.

## 7. Hardware component specifications and responsibilities

| Ref / quantity | Supplied item | Responsibility | Constraint / verification |
|---|---|---|---|
| U1 ×1 | ESP32-S3-Zero | Wearable compute, BLE, sensor coordination | Confirm exact board pinout, power path, antenna and GPIO constraints |
| U2 ×1 | TP4056 USB-C charger with DW01 protection; Rprog 4.7 kΩ listed | LiPo charge/protection board | Verify board implementation and charge current against cell datasheet; drawing warns many boards use 1.2 kΩ |
| BT1 ×1 | Protected 3.7 V, 500 mAh LiPo | Wearable energy store | Obtain cell datasheet, charge limits, connector polarity and protection details |
| U3 ×1 | MPU6050 (GY-521) | Accel/gyro motion stream | Verify breakout rails, pull-ups, interrupt and axis orientation |
| U4 ×1 | MAX30102 module | Optical PPG samples | Verify breakout rail and pull-ups; readings are not medical diagnoses |
| U5 ×1 | 0.96 in SSD1306 I²C OLED | Simple prompt display | Confirm module voltage and address |
| M1/Q1 ×1 each | 3 V coin vibration motor / 2N2222 | Haptic output with transistor switch | Confirm motor current, transistor pinout, diode orientation and GPIO drive path |
| SW1/SW2 ×1 each | Slide power isolation / snooze button | Battery/USB isolation / prompt snooze | Confirm switch current rating and debounce behavior |
| U6/U9/U10 ×3 | ESP32-C3 SuperMini | Bedroom, hallway, and washroom nodes | Exact C3 board and pinout revisions unrecorded |
| U7 ×1 | VL53L1X breakout | Washroom doorway distance observation | Verify breakout voltage, XSHUT, optical placement and status handling |
| U8 ×1 | 74AHCT125 DIP-14 | 3.3 V to 5 V LED data buffer | Verify package pinout, bypassing, unused inputs and output-enable wiring |
| LS1 ×1 | WS2812B strip, 30 LEDs, 5 V | Washroom visual cue | Confirm strip revision/current; start dim and limit brightness |
| PS1 ×1 | 5 V 3 A sealed adapter | Washroom node / strip supply | Keep outside washroom per drawing; verify approvals and installation environment |
| PS2/PS3 | 5 V 1 A USB adapters/cables; list says quantity 3 | Bedroom/hallway power, possible later band charging | Quantity/use is internally ambiguous; resolve before procurement |
| F1/C4/R6 | 2.5 A fuse / 1000 µF capacitor / 330 Ω | Strip rail protection/stability/data series | Verify fuse coordination, wiring and actual load |
| C1–C5, D1–D2, R1–R5 | Passives listed in component sheet | Decoupling, motor drive, battery divider, power isolation | Populate only after schematic and module-level review |

## 8. Hardware-software interaction

Drivers expose readings with value, unit, timestamp, validity/status, and quality metadata. Application logic consumes normalized events instead of reading registers directly. Sensor bus faults are surfaced to health monitoring. Actuator commands are bounded and idempotent where practical. A missing display or sensor must not block button handling or watchdog servicing.

## 9. Communication architecture and BLE workflow

The proposed first transport uses BLE advertisements from fixed room nodes. The wearable scans and records `{beacon_id, rssi_dbm, observed_at}`. A future bidirectional command path may use a GATT service; service UUIDs, security mode, central/peripheral roles, and hub transport are unresolved. Do not silently assume that the initial beacon-only transport supports remote prompt commands.

```mermaid
sequenceDiagram
  participant B as Room beacon
  participant W as Wearable scanner
  participant N as Normalizer
  participant C as Context estimator
  participant D as Decision / prompt manager
  B->>W: BLE advertisement (room ID, protocol version)
  W->>N: RSSI observation + monotonic timestamp
  N->>C: Validated, time-windowed observation
  C->>D: Room likelihoods + uncertainty + freshness
  D->>W: Local prompt request (local path) or queued command (future GATT)
  W-->>D: Display / vibration result (future acknowledgement)
```

See [data protocol](docs/software/data-protocol.md) for proposed fields and semantics.

## 10. Contextual awareness and decision-making architecture

The context estimator maintains a bounded state with confidence and freshness. Evidence sources include room beacon observations, motion features, device health, and user actions. Decision rules should use hysteresis and cooldowns to prevent oscillation. Missing evidence is `unknown`, not a negative event. Policy should prefer no prompt over a low-confidence or repeated prompt.

```mermaid
flowchart LR
  Raw[Sensor + BLE events] --> Norm[Normalize, timestamp, validate]
  Norm --> Features[Motion / optical quality / proximity features]
  Features --> State[Context state with confidence + age]
  State --> Rules[Rule evaluation]
  Rules --> Rank[Prompt eligibility, priority, cooldown]
  Rank --> Act[Display / vibration / doorway light]
  Act --> Feedback[Snooze, dismiss, acknowledge]
  Feedback --> State
  Health[Battery, sensor, bus, BLE health] --> State
```

## 11. Sensor acquisition and processing

Use monotonic time for interval calculations and wall-clock time only when reliably available. Preserve source and quality flags. Reject malformed, stale, non-finite, or out-of-range values; retain a diagnostic reason. Keep raw streams local by default. MPU samples may be downsampled into short windows for feature extraction. PPG processing must expose contact/motion quality and should not emit a physiologic estimate when quality is insufficient.

## 12. Activity recognition methodology

Initial features include acceleration magnitude, gravity-removed magnitude variance, gyro magnitude, and window-level movement energy. Labels such as stationary, moving, and transition are only heuristic categories until validated against a defined dataset and use population. “Fall-like” motion can be an exploratory event for evaluation only; it must not trigger an emergency claim or be described as validated fall detection. See [activity recognition methodology](docs/research/activity-recognition.md).

## 13. Room estimation and indoor proximity logic

Aggregate recent RSSI by beacon using robust statistics, expire observations after a configured interval, and return per-room likelihoods plus an explicit unknown/ambiguous result. Require margin and persistence before changing the dominant room. Beacon RSSI varies with orientation, body absorption, walls, multipath, transmit power and interference; it is coarse proximity evidence, not precise location. See [indoor positioning](docs/research/indoor-positioning.md).

## 14. Prompt generation and prioritization

Candidate prompts have an identifier, message key, priority, evidence, expiry, and target actuator. Eligibility checks include minimum context confidence, device availability, per-prompt cooldown, global quiet interval, and snooze state. Priority order is configurable, but safety-critical escalation is not implemented. Prompts should be short, concrete, familiar, non-coercive, and easy to dismiss; avoid shame, urgency without evidence, or multiple simultaneous cues.

## 15. Washroom assistance workflow

1. The node receives valid distance samples and applies configured approach/leave thresholds with hysteresis and a stable dwell period.
2. On a confirmed approach, it turns on a low, configured strip cue, with bounded brightness.
3. It advertises the washroom beacon identity for coarse wearable context.
4. On departure or timeout, it returns to the configured idle state.
5. Sensor fault or reboot enters a predictable safe state; it does not infer an emergency.

Thresholds, mounting geometry, dwell duration, brightness and timeout require installation testing and are not yet specified.

## 16. Power architecture

Wearable power uses the protected 3.7 V, 500 mAh LiPo through the TP4056/DW01 board and SW1 arrangement in the supplied drawing. The drawing explicitly cautions against powering the S3 USB port with SW1 in the unsafe position. Follow the sheet's programming/charging sequence only after the board circuit and battery are verified. Validate charge current from the actual Rprog value and cell datasheet; do not infer safety from the component label.

The washroom node uses external 5 V 3 A power with a 2.5 A fused strip rail; the bedroom and hallway nodes use separate USB supplies. The total strip load depends on actual LED behavior and should be measured. Use a current-limited bench supply for bring-up and never assume the adapter, fuse, wiring and connector combination is adequate without checking.

## 17. Failure handling and safety considerations

| Failure | Required response |
|---|---|
| I²C sensor absent / bus stuck | Mark device unhealthy; bounded retries; isolate/reset bus where supported; continue UI/button path |
| Low battery / invalid ADC | Report unknown or low-confidence; avoid fabricated percentage; prompt only if policy allows |
| BLE loss | Expire room evidence to unknown; avoid retaining stale room as current |
| VL53L1X invalid status | Do not change approach state from invalid data; report node fault |
| LED output fault / reboot | Start dark or low configured output; bounded brightness and runtime |
| Button bounce / held input | Debounce; one snooze event per press; cap snooze duration |
| Software watchdog/reset | Safe actuator outputs during startup; record reset cause if available |
| Optical motion artifact | Expose low quality; suppress estimate; never diagnose |
| Fall-like movement | Research event only; no clinical alarm or validated claim |

Electrical safety, battery thermal behavior, enclosure ingress, and human factors need formal review before deployment. This prototype is not a substitute for caregiver observation or emergency systems.

## 18. Privacy and data management

Use pseudonymous beacon identifiers and avoid patient names in advertisements or logs. Default to local processing and short-lived rolling windows. Store only what is needed for debugging or an explicitly approved evaluation; document retention, access, deletion, encryption, and consent before collecting real household data. Health-related streams are especially sensitive. No cloud path is defined in this baseline.

## 19. Technical requirements and constraints

| ID | Requirement |
|---|---|
| SYS-01 | Every event carries source, timestamp, units where applicable, validity and quality. |
| SYS-02 | Unknown/stale input is represented explicitly and never silently treated as absence. |
| SYS-03 | All prompt and actuator actions are bounded, rate-limited and auditable in simulation. |
| HW-01 | Firmware must not enable a GPIO until a reviewed board configuration supplies it. |
| HW-02 | Bus and module voltage compatibility is verified against exact module revisions. |
| BLE-01 | Room output is an estimate with confidence/freshness; RSSI is not precise location. |
| SAF-01 | Motion and optical outputs are non-diagnostic and not clinically validated. |
| PRIV-01 | No personally identifying data is placed in BLE advertisements. |
| TEST-01 | Core decision behavior is testable without physical hardware using deterministic inputs. |

## 20. Implementation methodology

Proceed from requirements and electrical review to interface/schema freeze, simulation, one-board-at-a-time bring-up, integrated scenarios, and supervised usability evaluation. Maintain a traceability link from each requirement to code and test. Keep hardware pin configuration separate from driver logic. Record actual board revisions and measured current/voltage before marking any hardware path verified. Detailed stages are in the [implementation roadmap](docs/implementation-roadmap.md).

## 21. Testing and validation

The included Python tests validate reference algorithms and failure semantics, not real sensor accuracy. Firmware validation remains blocked on Arduino-ESP32/PlatformIO dependency installation and exact hardware configuration. Bench tests should verify bus levels, current draw, charger behavior, LED peak load, thermal behavior, BLE observation repeatability and fault recovery. Scenario tests should cover room ambiguity, stale data, snooze, missing sensors, washroom threshold chatter, and battery uncertainty. Any human factors or clinical claims require appropriately designed research and oversight.

## 22. Unresolved engineering decisions

1. Exact ESP32-S3-Zero and ESP32-C3 SuperMini revisions and verified pin maps.
2. Whether three 5 V 1 A supplies are intended and which device the third powers.
3. Hub identity, role, operating system and transport; “Tab5” remains an unverified sheet note.
4. BLE advertisement payload, stable identifier provisioning, scan schedule, security and optional GATT command protocol.
5. I²C module pull-ups, voltage rails, addresses and bus recovery strategy.
6. VL53L1X mounting, thresholds, dwell, timeout and washroom lighting behavior.
7. LED strip exact revision, current budget, brightness ceiling, fuse coordination and wiring.
8. LiPo cell datasheet, TP4056 board revision, measured charge current and safe enclosure.
9. Data retention, operator access, consent and evaluation governance.
10. Validation dataset, activity labels, target population and acceptance criteria.

## References

Primary reference links and research sources are maintained in the [reading list](docs/research/reading-list.md). The supplied inventory and circuit sheets take precedence for this prototype's named parts; manufacturer sources are used to identify verification points, not to certify the assembled modules.
