

# Task 02 – Simulate Firmware

## Project Overview
This project simulates a basic firmware-based sensor monitoring system using Python.

It reads sensor data from a CSV file, compares each sensor value with its threshold, and assigns a simulated state.

## Technologies Used
- Python
- CSV files
- Visual Studio Code



## Working Principle
1. Reads sensor records from the input CSV file.
2. Checks whether required columns are available.
3. Validates sensor values and thresholds.
4. Compares each sensor value with its threshold.
5. Assigns a simulated state:
   - ALERT: Value is greater than the threshold.
   - NORMAL: Value is less than or equal to the threshold.
6. Generates an output CSV file.

## Validation Test Cases

| Test Case | Expected Result | Observed Result |
|---|---|---|
| Normal input | 24 records processed | Successful |
| Empty input | Error message displayed | Successful |
| Invalid sensor value | Invalid numeric value detected | Successful |

## Assumption
A sensor reading greater than its threshold is classified as ALERT. A reading equal to or below its threshold is classified as NORMAL.

## Limitations
- This is a software-based simulation.
- No physical sensors or microcontrollers are connected.
- The threshold logic is a simplified assumption for demonstration.

## How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Run:

```bash
python simulator.py
```

## Data Source
The project uses synthetic practice sensor data for educational purposes.
