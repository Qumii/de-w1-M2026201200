"""CSV-ni generatorla sətir-sətir oxuyur; pandas istifadə etmir."""
import csv
from collections import defaultdict
import tracemalloc

def rows(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield row

def parse_amount(value):
    """Nöqtə və vergüllə yazılmış onluq ədədləri float-a çevirir."""
    return float(value.replace(",", "."))

def aggregate(path):
    totals = defaultdict(float)
    bad_rows = 0
    row_count = 0
    tracemalloc.start()
    for row in rows(path):
        row_count += 1
        try:
            amount = parse_amount(row["amount"])
        except (ValueError, TypeError):
            bad_rows += 1
            continue
        totals[(row["category"], row["store"])] += amount
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return dict(totals), bad_rows, row_count, peak

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("csv_file")
    args = p.parse_args()
    result, bad, count, peak = aggregate(args.csv_file)
    print(f"Sətirlər: {count:,}")
    print(f"Çevrilməyən amount: {bad:,}")
    print(f"Aqreqasiya qrupları: {len(result)}")
    print(f"Peak yaddaş: {peak / 1024 / 1024:.2f} MB")
    for (category, store), total in sorted(result.items()):
        print(f"{category} | {store}: {total:.2f}")
