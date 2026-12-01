import argparse
import csv

parser = argparse.ArgumentParser(description="Show statistics of a CSV file")
parser.add_argument("filename", help="path to the CSV file")
args = parser.parse_args()

print("File:", args.filename)

with open(args.filename, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print("Rows:", len(rows))
    print("Columns:", ", ".join(reader.fieldnames))
    counts = {}
    for col in reader.fieldnames:
        counts[col] = 0
        for row in rows:
            if row[col] == "":
                counts[col] = counts[col] + 1

    parts = []
    for col in counts:
        parts.append(f"{col}={counts[col]}")
    print("Empty values:", ", ".join(parts))

    for col in reader.fieldnames:
        values = []
        is_number = True
        for row in rows:
            try:
                values.append(float(row[col]))
            except ValueError:
                is_number = f"{col}={counts[col]}"
        if is_number and len(values) > 0:
            avg = sum(values) / len(values)
            print(f"{col}: min={min(values)} max={max(values)} avg={avg:.2f}")