# Electrical requirements and bring-up controls

**Status:** Requirements and verification checklist; not a construction approval.

## Inventory-derived topology

| Rail / path | Supplied design | Required verification |
|---|---|---|
| Band cell | Protected 3.7 V, 500 mAh LiPo -> TP4056/DW01 board -> SW1 arrangement -> S3 board | Cell datasheet, board topology, polarity, charge current and USB interaction |
| Band sensor bus | S3 3V3 and shared I²C to MPU6050, MAX30102, OLED | Actual breakout pull-ups, VIH/VIL, rail support, address conflicts and idle levels |
| Motor | 3 V coin motor switched by 2N2222, R1=470 Ω, R2=10 kΩ, diode | Motor stall/start current, transistor pinout/gain/thermal margin, diode placement and GPIO current |
| Washroom logic | C3 and VL53L1X breakout | Exact C3 pinout, sensor board VIN behavior and XSHUT logic levels |
| Washroom strip | 5 V 3 A supply, 2.5 A fuse, WS2812B ×30, 74AHCT125 and 330 Ω data resistor | Actual current, cable/connector ratings, fuse location and time-current coordination, buffer bypassing and ground return |
| Beacon power | Individual 5 V 1 A USB adapters shown | Adapter output and cable suitability for selected boards |

## Constraints

- No firmware GPIO is assigned by this repository. Drawing labels are candidates that require board-revision verification.
- Do not power the S3 USB port and the battery circuit in a configuration that can back-feed either source. The supplied band drawing explicitly warns about SW1 and USB sequencing; verify the real circuit before following it.
- TP4056 charge current is set by the actual programming resistor and board layout. The component list states 4.7 kΩ; the drawing warns many boards use 1.2 kΩ. Measure/verify rather than assume.
- The bare MAX30102 requires distinct supply conditions; a breakout may add regulators and pull-ups. Inspect the exact module and measure bus idle voltage.
- Start WS2812B testing at low brightness with current-limited supply. Confirm all strip grounds and use the AHCT buffer exactly per datasheet and selected package pinout.
- Keep the listed mains adapter outside the washroom as the drawing indicates. Enclosure, splash, cable strain relief, and local electrical code review remain required.

## Bench bring-up sequence

1. Identify and photograph exact module/board revisions; record pin labels and datasheet links.
2. With power removed, verify wiring continuity, polarity, shorts, fuse placement and transistor/diode orientation.
3. Power rails individually from a current-limited bench source; measure unloaded and loaded voltages.
4. Validate I²C idle levels and addresses before connecting all modules; ensure pull-ups do not exceed device limits.
5. Validate the LiPo charging circuit separately with the cell manufacturer's charge limits and thermal observation.
6. Exercise motor and LED outputs with bounded patterns and measure peak/steady current.
7. Record results and deviations before enabling firmware features.

## Unresolved

Exact schematic source files, PCB/connector pinouts, battery datasheet, charger board revision, strip revision, supply certification, fuse characteristics, wire gauge and enclosure rating are absent. Resolve these before any user-worn or household deployment.
