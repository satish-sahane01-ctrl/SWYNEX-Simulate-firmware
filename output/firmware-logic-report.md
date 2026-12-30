# Task 02 — Simulate Firmware
## Logic
Simulator reads each CSV `value` as a numeric sensor reading and compares it with `threshold`.
**Assignment assumption:** `value > threshold` => `ALERT`; `value <= threshold` => `NORMAL`. Equality is NORMAL. The brief requires threshold state logic but does not specify boundary behavior, so this rule is explicitly documented and should be confirmed with the mentor if needed.
## Fields
Preserves `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, `status`. Output includes simulated read, threshold state, and source status.
## Workflow
Supplied CSV → simulated read → numeric threshold comparison → NORMAL/ALERT result → output CSV → validation logs.
## Limitations
Python desktop simulation only, not compiled MCU firmware. No physical sensor, ADC, GPIO, real-time sampling, calibration, hardware alarm, or production system. Input units are not converted; values are compared as provided. Fictional practice data only.
