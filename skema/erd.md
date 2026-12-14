# Skema Database

Database: SQLite (`harga.sqlite`), dibuat oleh `etl/muat.py` dari `skema/skema.sql`.

```mermaid
erDiagram
    DAERAH ||--o{ HARGA : mencatat
    KOMODITAS ||--o{ HARGA : dihargai
    KALENDER ||--o{ HARGA : pada
    KALENDER ||--o{ HARI_LIBUR : menandai
    DAERAH {
        integer kode_daerah PK
        text nama
    }
    KOMODITAS {
        text kode_komoditas PK
        text nama
        text satuan
    }
    KALENDER {
        text tanggal PK
        text awal_minggu
    }
    HARI_LIBUR {
        text tanggal PK, FK
        text jenis
        text nama PK
    }
    HARGA {
        text tanggal PK, FK
        integer kode_daerah PK, FK
        text kode_komoditas PK, FK
        integer harga
        integer janggal
    }
```

## Kunci tiap tabel

| Tabel | Kunci utama | Isi |
|---|---|---|
| daerah | kode_daerah | 12 kabupaten/kota |
| komoditas | kode_komoditas | 5 bahan |
| kalender | tanggal | Semua tanggal 2025 sampai 2027 |
| hari_libur | tanggal + nama | Libur nasional dan cuti bersama |
| harga | tanggal + kode_daerah + kode_komoditas | Satu harga per hari, daerah, bahan |

## Objek bantu
- `harga_mentah`: tabel penampung isi CSV apa adanya, dipakai pemeriksaan mutu. Tanpa kunci.
- `harga_analisis` (view): baris `harga` dengan `janggal = 0`.
- `harga_mingguan` (view): rata-rata, terendah, tertinggi, jumlah hari, dan perubahan dari minggu sebelumnya.
