-- G1: apakah kenaikan di atas 10% lebih sering pada minggu menjelang libur?
-- "Menjelang libur" = minggu itu atau minggu berikutnya memuat libur nasional atau cuti bersama.
-- Kolom *_tanpa_tanggal_libur adalah uji ulang: harga pada tanggal libur (yang umumnya
-- sama dengan hari sebelumnya) dikeluarkan sebelum rata-rata mingguan dihitung.
WITH minggu_libur AS (
    SELECT DISTINCT k.awal_minggu FROM hari_libur l JOIN kalender k USING (tanggal)
),
kerja AS (
    SELECT k.awal_minggu, h.kode_daerah, h.kode_komoditas, AVG(h.harga) AS rata
    FROM harga_analisis h JOIN kalender k USING (tanggal)
    WHERE h.tanggal NOT IN (SELECT tanggal FROM hari_libur)
    GROUP BY k.awal_minggu, h.kode_daerah, h.kode_komoditas
),
ubah_kerja AS (
    SELECT m.awal_minggu, m.kode_daerah, m.kode_komoditas,
           100.0 * (m.rata / s.rata - 1) AS perubahan_persen
    FROM kerja m
    JOIN kerja s ON s.kode_daerah = m.kode_daerah AND s.kode_komoditas = m.kode_komoditas
                AND s.awal_minggu = date(m.awal_minggu, '-7 days')
),
m AS (
    SELECT h.kode_komoditas, h.awal_minggu, h.perubahan_persen,
           u.perubahan_persen AS perubahan_kerja,
           CASE WHEN h.awal_minggu IN (SELECT awal_minggu FROM minggu_libur)
                  OR date(h.awal_minggu, '+7 days') IN (SELECT awal_minggu FROM minggu_libur)
                THEN 'Menjelang atau saat libur' ELSE 'Minggu lain' END AS kelompok
    FROM harga_mingguan h
    LEFT JOIN ubah_kerja u USING (awal_minggu, kode_daerah, kode_komoditas)
    WHERE h.perubahan_persen IS NOT NULL
)
SELECT k.nama AS komoditas, m.kelompok,
       COUNT(DISTINCT m.awal_minggu) AS jumlah_minggu,
       COUNT(*) AS pengamatan_daerah_minggu,
       SUM(m.perubahan_persen > 10) AS naik_di_atas_10,
       ROUND(100.0 * SUM(m.perubahan_persen > 10) / COUNT(*), 2) AS persen_naik_di_atas_10,
       COUNT(m.perubahan_kerja) AS pengamatan_tanpa_tanggal_libur,
       ROUND(100.0 * SUM(m.perubahan_kerja > 10) / COUNT(m.perubahan_kerja), 2) AS persen_naik_tanpa_tanggal_libur
FROM m JOIN komoditas k USING (kode_komoditas)
GROUP BY k.nama, m.kelompok
ORDER BY k.nama, m.kelompok;
