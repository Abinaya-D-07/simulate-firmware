
import csv
import os

INPUT_FILE = "Input/practice-data.csv"
OUTPUT_FILE = "Output/simulated_output.csv"

REQUIRED_COLUMNS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]


def simulate_firmware():

    if not os.path.exists(INPUT_FILE):
        print("ERROR: Input file not found")
        return

    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("ERROR: Input file is empty")
            return

        missing_columns = [
            column for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing_columns:
            print("ERROR: Missing required columns:", missing_columns)
            return

        records = list(reader)

    if not records:
        print("ERROR: Input file has no records")
        return

    for row_number, record in enumerate(records, start=2):
        try:
            value = float(record["value"])
            threshold = float(record["threshold"])

        except (ValueError, TypeError):
            print(f"ERROR: Invalid numeric value at row {row_number}")
            return

        if value > threshold:
            record["simulated_state"] = "ALERT"
        else:
            record["simulated_state"] = "NORMAL"

    os.makedirs("Output", exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )
        writer.writeheader()
        writer.writerows(records)

    print("Firmware simulation completed successfully")
    print("Total records:", len(records))
    print("Output generated:", OUTPUT_FILE)


if __name__ == "__main__":
    simulate_firmware()
