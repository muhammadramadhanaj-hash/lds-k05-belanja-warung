-- Skema database harga pangan (SQLite)
PRAGMA foreign_keys = ON;

CREATE TABLE daerah (
    kode_daerah INTEGER PRIMARY KEY,
    nama        TEXT NOT NULL UNIQUE
);

CREATE TABLE komoditas (
    kode_komoditas TEXT PRIMARY KEY,
    nama           TEXT NOT NULL UNIQUE,
    satuan         TEXT NOT NULL
);

-- Satu baris per tanggal, 2025 sampai 2027. awal_minggu adalah hari Senin.
CREATE TABLE kalender (
    tanggal     TEXT PRIMARY KEY,
    awal_minggu TEXT NOT NULL
);

INSERT INTO kalender (tanggal, awal_minggu)
WITH RECURSIVE hari(t) AS (
    SELECT '2025-01-01'
    UNION ALL
    SELECT date(t, '+1 day') FROM hari WHERE t < '2027-12-31'
)
SELECT t, date(t, 'weekday 0', '-6 days') FROM hari;

CREATE TABLE hari_libur (
    tanggal TEXT NOT NULL REFERENCES kalender (tanggal),
    jenis   TEXT NOT NULL CHECK (jenis IN ('libur_nasional', 'cuti_bersama')),
    nama    TEXT NOT NULL,
    PRIMARY KEY (tanggal, nama)
);

-- Tabel penampung: isi CSV apa adanya, dipakai untuk pemeriksaan mutu
CREATE TABLE harga_mentah (
    tanggal        TEXT,
    kode_daerah    TEXT,
    kode_komoditas TEXT,
    harga          TEXT
);

CREATE TABLE harga (
    tanggal        TEXT    NOT NULL REFERENCES kalender (tanggal),
    kode_daerah    INTEGER NOT NULL REFERENCES daerah (kode_daerah),
    kode_komoditas TEXT    NOT NULL REFERENCES komoditas (kode_komoditas),
    harga          INTEGER NOT NULL CHECK (harga > 0),
    janggal        INTEGER NOT NULL DEFAULT 0 CHECK (janggal IN (0, 1)),
    PRIMARY KEY (tanggal, kode_daerah, kode_komoditas)
);

-- Data yang dipakai analisis: tanpa baris yang ditandai janggal
CREATE VIEW harga_analisis AS
SELECT tanggal, kode_daerah, kode_komoditas, harga FROM harga WHERE janggal = 0;

-- Rata-rata mingguan dan perubahan dari minggu tepat sebelumnya
CREATE VIEW harga_mingguan AS
WITH m AS (
    SELECT k.awal_minggu, h.kode_daerah, h.kode_komoditas,
           AVG(h.harga) AS rata, MIN(h.harga) AS terendah,
           MAX(h.harga) AS tertinggi, COUNT(*) AS jumlah_hari
    FROM harga_analisis h
    JOIN kalender k USING (tanggal)
    GROUP BY k.awal_minggu, h.kode_daerah, h.kode_komoditas
)
SELECT m.*,
       100.0 * (m.rata / s.rata - 1) AS perubahan_persen
FROM m
LEFT JOIN m AS s
       ON s.kode_daerah = m.kode_daerah
      AND s.kode_komoditas = m.kode_komoditas
      AND s.awal_minggu = date(m.awal_minggu, '-7 days');
