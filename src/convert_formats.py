"""CSV -> JSONL və Parquet (Snappy/Zstandard) çevirmə və benchmark."""
import csv, json, os, time, statistics
from pathlib import Path

def load_packages():
    try:
        import pyarrow as pa
        import pyarrow.csv as pacsv
        import pyarrow.parquet as pq
    except ImportError as e:
        raise SystemExit("PyArrow yoxdur. Əvvəl: pip install -r requirements.txt") from e
    return pa, pacsv, pq

def convert(csv_path):
    pa, pacsv, pq = load_packages()
    src = Path(csv_path)
    stem = src.stem
    jsonl = src.with_name(stem + ".jsonl")
    snappy = src.with_name(stem + "_snappy.parquet")
    zstd = src.with_name(stem + "_zstd.parquet")

    # JSONL: hər sətir ayrıca JSON obyektidir.
    t0 = time.perf_counter()
    with open(src, encoding="utf-8", newline="") as f, open(jsonl, "w", encoding="utf-8") as out:
        for row in csv.DictReader(f):
            row["id"] = int(row["id"])
            row["amount"] = float(row["amount"].replace(",", "."))
            json.dump(row, out, ensure_ascii=False)
            out.write("\n")
    jsonl_write_seconds = time.perf_counter() - t0

    # CSV oxunarkən bütün sahələri mətn kimi götürürük; amount-u normallaşdırırıq.
    table = pacsv.read_csv(src, convert_options=pacsv.ConvertOptions(column_types={"amount": pa.string()}))
    amount_col = table["amount"].to_pylist()

    normalized = []

    for x in amount_col:
        value = x.as_py() if hasattr(x, "as_py") else x

        if isinstance(value, bytes):
            value = value.decode()

        normalized.append(float(str(value).replace(",", ".")))

    table = table.set_column(
        table.schema.get_field_index("amount"),
        "amount",
        pa.array(normalized, type=pa.float64())
    )

    results = []
    for codec, path in [("snappy", snappy), ("zstd", zstd)]:
        durations = []
        for _ in range(3):
            start = time.perf_counter()
            pq.write_table(table, path, compression=codec)
            durations.append(time.perf_counter() - start)

        results.append((codec, str(path), statistics.mean(durations)))

    return {
        "jsonl": str(jsonl),
        "jsonl_write_seconds": jsonl_write_seconds,
        "parquet": results
    }

if __name__ == "__main__":
    import sys
    print(convert(sys.argv[1]))
