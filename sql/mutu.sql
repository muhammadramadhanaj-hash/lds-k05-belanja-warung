-- Pemeriksaan mutu data. Query hanya membaca; tidak mengubah data.

-- name: M1-jumlah-baris
SELECT 'harga_mentah (sebelum dibersihkan)' AS tabel, COUNT(*) AS baris FROM harga_mentah
UNION ALL SELECT 'harga (sesudah dibersihkan)', COUNT(*) FROM harga
UNION ALL SELECT 'harga_analisis (tanpa baris janggal)', COUNT(*) FROM harga_analisis;

-- name: M2-baris-ganda
SELECT COUNT(*) AS kunci_ganda, COALESCE(SUM(n - 1), 0) AS baris_berlebih
FROM (SELECT COUNT(*) AS n FROM harga_mentah
      GROUP BY trim(tanggal), trim(kode_daerah), trim(kode_komoditas) HAVING COUNT(*) > 1);

-- name: M3-nilai-kosong
SELECT SUM(COALESCE(trim(tanggal), '') = '') AS tanggal_kosong,
       SUM(COALESCE(trim(kode_daerah), '') = '') AS daerah_kosong,
       SUM(COALESCE(trim(kode_komoditas), '') = '') AS komoditas_kosong,
       SUM(COALESCE(trim(harga), '') = '') AS harga_kosong
FROM harga_mentah;

-- name: M4-nilai-janggal
SELECT SUM(trim(harga) GLOB '*[^0-9]*') AS harga_bukan_angka,
       SUM(CAST(harga AS INTEGER) <= 0) AS harga_nol_atau_negatif,
       SUM(CAST(harga AS INTEGER) < 5000 OR CAST(harga AS INTEGER) > 200000) AS di_luar_5rb_200rb,
       SUM(tanggal < '2025-01-01' OR tanggal > date('now', '+1 day')) AS tanggal_luar_rentang,
       SUM(strftime('%w', tanggal) IN ('0', '6')) AS jatuh_akhir_pekan
FROM harga_mentah;

-- name: M5-ejaan-nama
SELECT 'daerah' AS tabel, COUNT(*) AS baris, COUNT(DISTINCT lower(trim(nama))) AS nama_unik,
       SUM(nama <> trim(nama)) AS berspasi_tepi FROM daerah
UNION ALL
SELECT 'komoditas', COUNT(*), COUNT(DISTINCT lower(trim(nama))), SUM(nama <> trim(nama)) FROM komoditas;

-- name: M6-tanggal-hilang-per-daerah
-- Pembanding: semua tanggal yang punya data di minimal satu daerah
WITH tgl AS (SELECT DISTINCT tanggal FROM harga),
     harus AS (SELECT t.tanggal, d.kode_daerah, k.kode_komoditas FROM tgl t, daerah d, komoditas k)
SELECT d.nama AS daerah, COUNT(*) AS pengamatan_seharusnya,
       SUM(h.harga IS NULL) AS pengamatan_hilang,
       COUNT(DISTINCT CASE WHEN h.harga IS NULL THEN x.tanggal END) AS tanggal_terdampak
FROM harus x
JOIN daerah d USING (kode_daerah)
LEFT JOIN harga h ON h.tanggal = x.tanggal AND h.kode_daerah = x.kode_daerah AND h.kode_komoditas = x.kode_komoditas
GROUP BY d.nama
ORDER BY pengamatan_hilang DESC, d.nama;

-- name: M7-hari-kerja-tanpa-data
SELECT k.tanggal, COALESCE(group_concat(l.nama, '; '), '(bukan hari libur)') AS keterangan
FROM kalender k
LEFT JOIN hari_libur l USING (tanggal)
WHERE k.tanggal BETWEEN (SELECT MIN(tanggal) FROM harga) AND (SELECT MAX(tanggal) FROM harga)
  AND strftime('%w', k.tanggal) NOT IN ('0', '6')
  AND NOT EXISTS (SELECT 1 FROM harga h WHERE h.tanggal = k.tanggal)
GROUP BY k.tanggal
ORDER BY k.tanggal;

-- name: M8-data-pada-hari-libur
SELECT h.tanggal, l.jenis, l.nama, COUNT(*) AS baris_harga
FROM harga h JOIN hari_libur l USING (tanggal)
GROUP BY h.tanggal, l.jenis, l.nama
ORDER BY h.tanggal;

-- name: M11-harga-sama-pada-hari-libur
-- Apakah harga pada hari libur lebih sering sama persis dengan pengamatan sebelumnya?
WITH u AS (
    SELECT tanggal, harga,
           LAG(harga) OVER (PARTITION BY kode_daerah, kode_komoditas ORDER BY tanggal) AS sebelumnya
    FROM harga
)
SELECT CASE WHEN tanggal IN (SELECT tanggal FROM hari_libur) THEN 'Hari libur atau cuti bersama'
            ELSE 'Hari kerja biasa' END AS kelompok,
       COUNT(*) AS pengamatan,
       SUM(harga = sebelumnya) AS sama_dengan_sebelumnya,
       ROUND(100.0 * SUM(harga = sebelumnya) / COUNT(*), 2) AS persen_sama
FROM u
WHERE sebelumnya IS NOT NULL
GROUP BY kelompok
ORDER BY kelompok;

-- name: M9-lompatan-harian
-- Perubahan lebih dari 30 persen dibanding pengamatan sebelumnya pada deret yang sama
WITH u AS (
    SELECT tanggal, kode_daerah, kode_komoditas, harga,
           LAG(harga) OVER w AS sebelumnya, LAG(tanggal) OVER w AS tanggal_sebelumnya
    FROM harga
    WINDOW w AS (PARTITION BY kode_daerah, kode_komoditas ORDER BY tanggal)
)
SELECT u.tanggal, u.tanggal_sebelumnya, d.nama AS daerah, k.nama AS komoditas,
       u.sebelumnya, u.harga, ROUND(100.0 * (u.harga - u.sebelumnya) / u.sebelumnya, 1) AS persen
FROM u JOIN daerah d USING (kode_daerah) JOIN komoditas k USING (kode_komoditas)
WHERE ABS(u.harga - u.sebelumnya) > 0.30 * u.sebelumnya
ORDER BY ABS(persen) DESC, u.tanggal;

-- name: M10-harga-tidak-berubah
-- Deret harga yang sama persis selama 20 pengamatan berturut-turut atau lebih
WITH u AS (
    SELECT tanggal, kode_daerah, kode_komoditas, harga,
           ROW_NUMBER() OVER (PARTITION BY kode_daerah, kode_komoditas ORDER BY tanggal)
         - ROW_NUMBER() OVER (PARTITION BY kode_daerah, kode_komoditas, harga ORDER BY tanggal) AS kelompok
    FROM harga
)
SELECT d.nama AS daerah, k.nama AS komoditas, u.harga, MIN(u.tanggal) AS mulai,
       MAX(u.tanggal) AS selesai, COUNT(*) AS pengamatan
FROM u JOIN daerah d USING (kode_daerah) JOIN komoditas k USING (kode_komoditas)
GROUP BY u.kode_daerah, u.kode_komoditas, u.harga, u.kelompok
HAVING COUNT(*) >= 20
ORDER BY pengamatan DESC, d.nama, k.nama;

-- name: M12-baris-ditandai
SELECT h.tanggal, d.nama AS daerah, k.nama AS komoditas, h.harga
FROM harga h JOIN daerah d USING (kode_daerah) JOIN komoditas k USING (kode_komoditas)
WHERE h.janggal = 1
ORDER BY h.tanggal;
