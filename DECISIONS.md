# DECISIONS — Həftə 1

## Qərar 1. CSV faylının sətir-sətir oxunması

**Seçilən yanaşma:** Python-un `csv.DictReader` və generator mexanizmindən istifadə etmək.

**Alternativ:** Bütün CSV faylını Pandas vasitəsilə yaddaşa yükləmək.

**Səbəb:** Dataset böyük olduğuna görə məlumatları sətir-sətir emal etmək yaddaş istifadəsini azaltmağa imkan verir. Həmçinin tapşırıqda generatorla emal tələb olunur.

## Qərar 2. Vergüllə yazılmış amount dəyərlərinin normallaşdırılması

**Seçilən yanaşma:** `amount` sütunundakı vergül işarəsini nöqtə ilə əvəz etmək və sonra ədədi tipə çevirmək.

**Alternativ:** Çevrilməyən sətirləri silmək və ya nəzərə almamaq.

**Səbəb:** Datasetdə 2 717 dəyər vergüllə onluq ayırıcı kimi yazılmışdı. Bu dəyərləri silmək satış məbləğinin itirilməsinə səbəb olardı. Normallaşdırma nəticəsində bütün dəyərlər düzgün çevrildi.

## Qərar 3. Parquet üçün iki sıxılma üsulunun yoxlanılması

**Seçilən yanaşma:** Parquet formatında həm Snappy, həm də Zstd sıxılmasından istifadə etmək.

**Alternativ:** Yalnız bir sıxılma üsulunu seçmək.

**Səbəb:** İki üsulun fayl ölçüsü və oxuma sürəti baxımından fərqini müqayisə etmək istədim. Ölçmələrdə Zstd daha kiçik fayl yaratdı, Snappy isə yalnız amount sütununun oxunmasında daha sürətli oldu.

## Qərar 4. Pandas və DuckDB ilə eyni aqreqasiyanın aparılması

**Seçilən yanaşma:** Hər iki alətlə kateqoriya və mağaza üzrə eyni aqreqasiyanı hesablamaq.

**Alternativ:** Yalnız bir alətdən istifadə etmək.

**Səbəb:** İki yanaşmanın sürətini, yaddaş istifadəsini və nəticələrinin uyğunluğunu müqayisə etmək mümkün oldu. Hər iki üsul 24 eyni aqreqasiya qrupu yaratdı.

## Qərar 5. Dataset və virtual mühitin GitHub-a yüklənməməsi

**Seçilən yanaşma:** `.gitignore` faylında `.venv/` və yaradılmış dataset fayllarını qeyd etmək.

**Alternativ:** Bütün layihə fayllarını GitHub-a yükləmək.

**Səbəb:** Virtual mühit və böyük dataset faylları repozitoriyanın ölçüsünü lazımsız artırır. Buna görə yalnız kod, sənədlər və layihə üçün vacib faylların GitHub-a əlavə edilməsi qərara alındı.