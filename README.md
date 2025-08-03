#  Capstone 1 : NYC Taxi Trip Data Processing
## Deskripsi
 Pada Capstone modul 1 JC-Data Enginner Online Purwadhika ini bertujuan untuk `extract`, `transform`, dan `agregat` data dari [TLC Trip Record](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page). Data ini akan di muat sesuai sesuai parameter yang di tentukan dalam execute program, dan mentransformasi data awal dari format Parquet ke CSV. Proyek ini juga dikemas menggunakan Docker secara end-to-end untuk kemudahan deploy dan reproduksi. 

## ERD Diagram NYC Taxi Trip Data Processing
![workflow](images/caps1.jpg)
> Diagram arsitektur di atas menunjukan workflow capstone project 1. pada proyek capstone ini:

`extract data`:
- extract data, mengunduh file data dari website [TLC Trip Record](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

`preprocessing data`:
- Normalisasi kolom
- Format datetime
- Handling nilai null/nan
- merge dengan file zone lookup
- simpan dalam output file csv

`Agregasi data untuk analisis statistik`:
- Total trip per bulan
- Rata-rata durasi perjalanan
- Total penumpang dan jarak
- simpan dalam output file csv

### File APP
  - `main.py` = File utama yang menjalankan keseluruhan pipeline ETL (Extract – Transform – Load) berdasarkan parameter input pengguna.
  - `requirements.txt` = daftar library Python yang dibutuhkan untuk menjalankan seluruh pipeline.
  - `Dockerfile` = Dockrize program NYC Taxi Trip Data Processing.

### File Modules
  - `extract.py` = sebagai generate link url dan downloader
  - `trasform.py` = sebagai trasnform file parquet ke csv dan agregat data

### Build DOCKER
```docker build -f app/Dockerfile -t {nama image}```

```docker run --rm -v "$(pwd)/app/taxi/:/app/taxi/" {nama image} -t{Type} -y{year} -m{month}```

### Parameter
```bash
-t, --type = menunjukan parameter tipe taksi (`yellow`, `green`, `fhv`, `fhvhv`)
-y, --year = menunjukan parameter tahun (`2009–2025`)
-m, --month = menunjukan parameter bulan (`1–12`)



