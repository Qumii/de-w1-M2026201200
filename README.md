# Həftə 1 — Mühit, formatlar və böyük fayllar

## Tələbə ID
`M2026201200`

Generator `int(sys.argv[1])` tələb etdiyi üçün `M` hərfi deyil, ID-nin rəqəmsal hissəsi ötürülür: `2026201200`.

## Windows-da işə salınma
```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python gen_w1.py 2026201200
python src/streaming.py sales_2026201200.csv
python src/convert_formats.py sales_2026201200.csv
python -c "from src.benchmarks import *; p='sales_2026201200.csv'; a,t=timed(lambda:pandas_aggregate(p)); print('Pandas',t,len(a)); b,t=timed(lambda:duckdb_aggregate(p)); print('DuckDB',t,len(b))"
```

## Linux/macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python gen_w1.py 2026201200
python src/streaming.py sales_2026201200.csv
python src/convert_formats.py sales_2026201200.csv
```

## Vacib
- `sales_2026201200.csv` və çevrilmiş data faylları `.gitignore`-a daxildir; GitHub-a yükləmə.
- `REPORT.md` daxilindəki boşluqları öz kompüterindəki ölçmələrlə doldur.
- Ekran görüntülərində `whoami`, `date` və tələbə ID-si görünməlidir.
- Müəllim ən azı 5 mənalı commit tələb edir. Məsələn: mühit, generator, streaming, format çevirmə, benchmark və hesabat üçün ayrı commit-lər et.
