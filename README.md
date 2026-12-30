# SWYNEX Internship Task 02 — Simulate Firmware
## Files
- `simulate_firmware.py`: runnable simulator.
- `input/`: supplied practice data, data dictionary, mock input and validation template, preserved unchanged.
- `output/firmware-simulation-output.csv`: results for supplied records.
- `output/firmware-logic-report.md`: logic, assumption and limitations.
- `validation/validation-results.csv`: expected/observed outcomes.
- `validation/`: synthetic test inputs.
- `evidence/`: execution logs.
## Run
`python simulate_firmware.py input/practice-data.csv output/firmware-simulation-output.csv`
Negative tests should be rejected:
`python simulate_firmware.py validation/T02_empty_input.csv validation/empty-output.csv`
`python simulate_firmware.py validation/T03_invalid_sensor.csv validation/invalid-output.csv`
Boundary test:
`python simulate_firmware.py validation/T04_equal_threshold.csv validation/boundary-output.csv`
## Assumption
Reading above threshold is ALERT; at or below threshold is NORMAL. Confirm this rule with mentor if intended behavior differs. Original `status` is preserved as metadata, not overwritten by computed state.
