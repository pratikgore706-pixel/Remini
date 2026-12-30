# Indoor positioning and BLE proximity

## Intended use

Remini uses BLE observations to infer a coarse room context such as bedroom, hallway, washroom, or unknown. It does not estimate coordinates or distance in meters. Strongest-recent-beacon evidence is heuristic and should be combined with persistence and other context.

## Why RSSI is limited

RSSI depends on transmit power, antenna characteristics, device orientation, body absorption, walls, furniture, multipath, interference, scan timing, and implementation filtering. The relationship between RSSI and distance is not stable indoors. Recent studies explicitly note temporal fluctuation, obstacles, human presence and interference as localization error sources ([Kwon & Clifford 2025](https://doi.org/10.1049/dgt2.70001); [Marek et al. 2021](https://doi.org/10.1007/978-3-030-92604-5_26)).

## Proposed estimator

1. Accept only observations with a known configured room ID, finite RSSI, and valid monotonic timestamp.
2. Keep a short rolling window per beacon; expire stale data.
3. Use a robust statistic (initial reference code uses median) rather than a single sample.
4. Require a minimum sample count and a configured margin over the next candidate.
5. Return room ID, heuristic confidence, score map, age and reason. If there is no margin or data is stale, return `unknown`.
6. Apply state-level persistence/hysteresis before changing visible context.

The reference implementation scores median RSSI and derives a simple margin confidence. It is a software baseline, not calibrated probability. Its thresholds must be tuned in the actual layout without turning RSSI into a precise location claim.

## Deployment and validation

Measure at multiple body orientations and heights, open/closed doors, likely walking routes, stationary boundary points, and different times. Include empty-room and occupied-room observations. Record beacon placement, board revision, firmware, transmit power, scan interval, and environmental conditions. Evaluate room confusion and unknown rate with ground truth. A small three-room installation should prefer conservative ambiguity over false certainty.

## Alternatives / future research

BLE direction finding or channel sounding, additional anchors, UWB, or sensor fusion may improve some use cases but require compatible hardware, installation, and validation. They are not part of the supplied inventory or current implementation.
