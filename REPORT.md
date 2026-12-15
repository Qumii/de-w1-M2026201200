# Həftə 1 — Fərdi tapşırıq hesabatı

**Tələbə ID:** `M2026201200`  
**Generatora verilən rəqəmsal ID:** `2026201200`  
**Dataset:** `sales_2026201200.csv`

## 1. Data haqqında

Generator `800 000 + (2026201200 × 7919) % 400 000` düsturu ilə **902 800** data sətri yaratdı. Başlıq sətri ilə birlikdə faylda 902 801 sətir var.

- CSV ölçüsü: **36.88 MB**.
- Kateqoriya sayı: 6; mağaza sayı: 4.

## 2. Generatorla emal

`src/streaming.py` CSV-ni `csv.DictReader` və generator vasitəsilə sətir-sətir oxuyur; pandas istifadə etmir.

- Oxunan data sətri: **902 800**
- Vergüllə yazılmış `amount` dəyərləri: **2 717**
- Düzgün normallaşdırıldıqdan sonra ədədə çevrilməyən sətir: **0**
- Kateqoriya × mağaza aqreqasiya qrupu: **24**
- `tracemalloc` maksimum yaddaşı: **0.07 MB**
- `amount` ümumi cəmi: **29 883 561.82**

İzah: generator `amount` dəyərinin təxminən 0.3%-ni vergüllə onluq ayırıcı kimi yazır. Bu 2 717 sətri birbaşa `float("12,34")` ilə çevirmək mümkün deyil. `,` işarəsini `.` ilə əvəz etdikdən sonra bütün dəyərlər çevrildi; buna görə düzgün emaldan sonra çevrilməyən sətir sayı sıfırdır. Bu sətrləri atmaq əvəzinə normallaşdırmaq satış cəminin itməsinin qarşısını alır.

`store` sütunundakı `Bakı, Nərimanov` dəyəri və vergüllü `amount` CSV yazıcısı tərəfindən dırnaq içində saxlanılır. CSV oxuyucusu dırnaq daxilindəki vergülü sahə ayırıcısı saymır; sütunlar sürüşmür.

## 3. Formatların müqayisəsi

`src/convert_formats.py` CSV-ni JSON Lines, Parquet Snappy və Parquet Zstandard formatına çevirir. `src/benchmarks.py` tam oxuma və yalnız `amount` sütununu oxuma müddətlərini üç dəfə ölçüb ortanı hesablayır.

| Format | Ölçü (MB) | Tam oxuma (s) | Yalnız amount (s) |
|---|---:|---:|---:|
| JSON Lines | 88.11 | 0.6790 | 3.3104 |
| Parquet Snappy | 6.95 | 0.7510 | 0.0059 |
| Parquet Zstd | 4.29 | 0.0700 | 0.0090 |

**Nəticələrin təhlili:**

- JSON Lines formatı ən böyük fayl ölçüsünə malikdir.
- Parquet Snappy JSON Lines ilə müqayisədə daha az yer tutur.
- Parquet Zstd ən kiçik fayl ölçüsünü təmin edib.
- Yalnız `amount` sütununu oxumaq üçün Snappy daha sürətli nəticə göstərib.
- Tam oxuma zamanı Zstd ən sürətli nəticəni göstərib.

Yazma müddətləri ayrıca ölçülərək əlavə edilməlidir.

## 4. Üç üsulun müqayisəsi

| Üsul | Müddət (s) | Peak yaddaş (MB) | Nəticə |
|---|---:|---:|---|
| Python generator | Ölçülməyib | 0.07 | 24 qrup |
| Pandas chunksize | 1.0481 | 44.66 | 24 qrup |
| DuckDB | 0.5789 | 3.25 | 24 qrup |

**Müqayisənin nəticəsi:**

Pandas və DuckDB eyni dataset üzərində eyni 24 aqreqasiya qrupunu yaradıb. Açarlar tam uyğun gəlib (`True`). Məbləğlər arasındakı maksimum fərq təxminən `2.56 × 10⁻⁹` olub. Bu, çox kiçik yuvarlaqlaşdırma fərqidir.

Ölçmələrə əsasən DuckDB Pandas-dan daha sürətli işləyib və `tracemalloc` ilə ölçülən Python yaddaş istifadəsi daha az olub.

*Qeyd: `tracemalloc` Python yaddaş ayırmalarını ölçür; DuckDB kimi native kitabxanaların bütün C/C++ yaddaşını əhatə etmir.*

## 5. Nəticə

Datasetdəki 902 800 sətrin hamısı oxundu. Vergüllə onluq ayırıcı kimi yazılmış 2 717 `amount` dəyəri normallaşdırılaraq düzgün ədədə çevrildi. Nəticədə 0 sətir itirildi və 24 kateqoriya-mağaza qrupu hesablandı.

Format müqayisəsində Parquet Zstd ən kiçik fayl ölçüsünü, tam oxuma zamanı isə ən yaxşı sürəti göstərdi. Yalnız `amount` sütununun oxunmasında Parquet Snappy daha sürətli oldu.

Aqreqasiya müqayisəsində DuckDB Pandas-dan daha sürətli nəticə verdi. Hər iki üsul eyni aqreqasiya qruplarını hesabladı.

## 6. Sınaq etdiyim alətlər

- `wc -l`: fayldakı sətirlərin sayını yoxlamaq üçün.
- `du -h`: faylın diskdə tutduğu yeri görmək üçün.
- `python -m cProfile`: proqramın vaxt aparan hissələrini müəyyən etmək üçün.
- `tracemalloc`: Python yaddaş istifadəsini ölçmək üçün.
- `time.perf_counter()`: əməliyyatların icra müddətini ölçmək üçün.