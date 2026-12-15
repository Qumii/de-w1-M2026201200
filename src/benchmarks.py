"""Pandas chunksize və DuckDB aqreqasiyası + format oxuma benchmarkları."""
import csv, time, statistics
from pathlib import Path

def pandas_aggregate(path, chunksize=100_000):
    import pandas as pd
    totals = {}
    for chunk in pd.read_csv(path, chunksize=chunksize, dtype={"amount": "string"}):
        chunk["amount"] = pd.to_numeric(chunk["amount"].str.replace(",", ".", regex=False), errors="coerce")
        grouped = chunk.groupby(["category", "store"], dropna=False)["amount"].sum()
        for key, value in grouped.items():
            totals[key] = totals.get(key, 0.0) + float(value)
    return totals

def duckdb_aggregate(path):
    import duckdb
    # read_csv_auto sütun tiplərini təxmin edir; amount qarışıq yazıldığına görə VARCHAR.
    con = duckdb.connect()
    query = """
      SELECT category, store,
             SUM(TRY_CAST(REPLACE(CAST(amount AS VARCHAR), ',', '.') AS DOUBLE)) AS total
      FROM read_csv(?, all_varchar=true, header=true)
      GROUP BY category, store
    """
    rows = con.execute(query, [str(path)]).fetchall()
    con.close()
    return {(r[0], r[1]): float(r[2]) for r in rows}

def timed(fn, repeats=3):
    values, result = [], None
    for _ in range(repeats):
        start = time.perf_counter()
        result = fn()
        values.append(time.perf_counter() - start)
    return result, statistics.mean(values)

def read_benchmarks(csv_path):
    import pyarrow.parquet as pq
    import pyarrow.json as pajson
    base = Path(csv_path)
    paths = [base.with_suffix(".jsonl"),
             base.with_name(base.stem + "_snappy.parquet"),
             base.with_name(base.stem + "_zstd.parquet")]
    output = []
    for path in paths:
        if not path.exists():
            continue
        def full_read():
            if path.suffix == ".jsonl":
                import json
                with open(path, encoding="utf-8") as f:
                    return sum(1 for _ in f)
            return pq.read_table(path).num_rows
        _, full_time = timed(full_read)
        def amount_read():
            if path.suffix == ".jsonl":
                import json
                with open(path, encoding="utf-8") as f:
                    return sum(1 for line in f if json.loads(line).get("amount") is not None)
            return pq.read_table(path, columns=["amount"]).num_rows
        _, amount_time = timed(amount_read)
        output.append({"file": path.name, "size_mb": path.stat().st_size/1024**2,
                       "full_read_s": full_time, "amount_read_s": amount_time})
    return output
