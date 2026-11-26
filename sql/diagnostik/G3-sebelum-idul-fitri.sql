-- G3: harga 14 hari sebelum Idul Fitri dibanding 14 hari sebelum masa itu (hari ke-28 sampai ke-15)
WITH lebaran AS (
    SELECT substr(tanggal, 1, 4) AS tahun, MIN(tanggal) AS hari_h
    FROM hari_libur
    WHERE nama = 'Idul Fitri' AND jenis = 'libur_nasional'
    GROUP BY tahun
),
p AS (
    SELECT l.tahun, h.kode_komoditas, h.harga,
           CASE WHEN h.tanggal >= date(l.hari_h, '-14 days') THEN 'sebelum' ELSE 'pembanding' END AS kelompok
    FROM lebaran l
    JOIN harga_analisis h ON h.tanggal >= date(l.hari_h, '-28 days') AND h.tanggal < l.hari_h
)
SELECT k.nama AS komoditas, p.tahun,
       CAST(ROUND(AVG(CASE WHEN kelompok = 'pembanding' THEN harga END)) AS INTEGER) AS rata_h28_sampai_h15,
       CAST(ROUND(AVG(CASE WHEN kelompok = 'sebelum' THEN harga END)) AS INTEGER) AS rata_h14_sampai_h1,
       ROUND(100.0 * (AVG(CASE WHEN kelompok = 'sebelum' THEN harga END)
                    / AVG(CASE WHEN kelompok = 'pembanding' THEN harga END) - 1), 2) AS selisih_persen,
       SUM(kelompok = 'pembanding') AS pengamatan_pembanding,
       SUM(kelompok = 'sebelum') AS pengamatan_sebelum
FROM p JOIN komoditas k USING (kode_komoditas)
GROUP BY k.nama, p.tahun
ORDER BY k.nama, p.tahun;
