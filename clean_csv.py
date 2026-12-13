"""Clean a messy CSV: trim spaces, tidy headers, drop empty and duplicate rows."""
import argparse
import csv
import os


def clean_rows(rows):
    """Return cleaned rows. The first row is treated as the header."""
    if not rows:
        return []
    header = ["_".join(cell.strip().lower().split()) for cell in rows[0]]
    cleaned, seen = [header], set()
    for row in rows[1:]:
        values = tuple(" ".join(cell.split()) for cell in row)
        if not any(values) or values in seen:
            continue
        seen.add(values)
        cleaned.append(list(values))
    return cleaned


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("output")
    args = parser.parse_args()

    if os.path.exists(args.output) and os.path.samefile(args.input, args.output):
        parser.error("output must be a different file from input")

    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    cleaned = clean_rows(rows)
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(cleaned)
    print(f"Rows in: {max(len(rows) - 1, 0)}, rows out: {max(len(cleaned) - 1, 0)}")


if __name__ == "__main__":
    main()
