"""Clean a messy monthly sales file. Finished example for Lesson 9.

Run:  uv run clean_sales.py messy-march.csv clean-march.csv
"""
import csv
import sys
from datetime import datetime

DATE_STYLES = ["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"]  # 03/03/2026 is read as day/month
KNOWN_REGIONS = {"north": "North", "south": "South", "west": "West", "wset": "West"}


def clean_date(text):
    for style in DATE_STYLES:
        try:
            return datetime.strptime(text.strip(), style).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"Date not understood: {text!r}")


def clean_number(text):
    text = text.replace("$", "").replace(",", "").strip()
    return int(float(text)) if text else ""


def main(source, target):
    cleaned, notes, seen = [], [], set()
    with open(source, newline="") as file:
        for line, row in enumerate(csv.DictReader(file), start=2):
            if not any(value.strip() for value in row.values()):
                notes.append(f"Line {line}: removed, empty")
                continue
            region = row["region"].strip().lower()
            if region not in KNOWN_REGIONS:
                raise ValueError(f"Line {line}: unknown region {row['region']!r}")
            record = (
                clean_date(row["date"]),
                KNOWN_REGIONS[region],
                clean_number(row["units"]),
                clean_number(row["revenue"]),
            )
            if record in seen:
                notes.append(f"Line {line}: removed, exact duplicate")
                continue
            if record[2] == "":
                notes.append(f"Line {line}: units missing, left blank for a person to check")
            seen.add(record)
            cleaned.append(record)

    with open(target, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Region", "Units", "Revenue"])
        writer.writerows(cleaned)

    print(f"Rows kept: {len(cleaned)}")
    print(f"Total revenue: ${sum(row[3] for row in cleaned):,}")
    print("\n".join(notes))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: uv run clean_sales.py <messy file> <clean file>")
    main(sys.argv[1], sys.argv[2])
