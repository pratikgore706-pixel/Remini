# Software data protocol

## Status and transport

This is a proposed versioned logical schema, not a finalized BLE GATT profile. Initial room beacon code emits a local name shaped like `RM1:<room-id>` as a bring-up scaffold. UUID allocation, compact payload encoding, security, command transport and hub interface remain open decisions. Do not treat this placeholder as a production protocol.

## Event envelope

| Field | Type | Rule |
|---|---|---|
| `schema` | string | Versioned name, e.g. `remini.imu.window.v1` |
| `device_id` | opaque string | Stable device label; no patient name or direct identifier |
| `source` | string | Sensor/transport source |
| `timestamp_ms` | integer | Monotonic device time; wall time is optional metadata |
| `sequence` | integer | Per-source rolling sequence for gap detection |
| `valid` | boolean | False when acquisition/status/quality checks fail |
| `quality` | number/null | Documented normalized quality or null if not available |
| `payload` | object | Typed values with explicit units |

Example (JSON for logs/tests; BLE encoding not decided):

```json
{
  "schema": "remini.ble.observation.v1",
  "device_id": "band-local-01",
  "source": "ble-scanner",
  "timestamp_ms": 183000,
  "sequence": 91,
  "valid": true,
  "quality": null,
  "payload": {"beacon_id": "hallway", "rssi_dbm": -57}
}
```

## Event types

| Event | Required payload | Notes |
|---|---|---|
| `imu.sample` | ax/ay/az in `g`; gx/gy/gz in `deg/s` | Include window rate/count; preserve invalid or dropped-sample indication |
| `optical.raw` | channel sample(s), sensor status | Raw optical signal only; no diagnosis |
| `ble.observation` | pseudonymous beacon ID, RSSI dBm | One observation, not a room assertion |
| `range.sample` | distance mm, ranging status | Invalid status must not update doorway state |
| `device.health` | online, battery fraction or null, sensor faults | Unknown battery remains null |
| `prompt.action` | prompt key, action (`shown`, `snoozed`, `dismissed`) | Avoid storing message content if a key suffices |

## Timing and validation

Use monotonic timestamps for expiry and cooldown. Receivers reject future timestamps, stale data, unknown schema versions, nonfinite numeric fields, and out-of-range normalized quality. Preserve an invalid event reason locally for diagnostics. Room estimates include confidence, evidence age and unknown/ambiguous reason. No event is a diagnosis.

## BLE security and privacy decisions

Provision non-identifying room IDs. Decide whether identifiers rotate, how devices authenticate, and whether GATT commands are required. Do not put user identity or health data in advertisements. Define replay handling, pairing, encryption, key storage, retention, deletion, and authorized access before real household use.
