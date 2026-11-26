-- D1: harga rata-rata, terendah, dan tertinggi per minggu, per daerah dan bahan
SELECT m.awal_minggu, d.nama AS daerah, k.nama AS komoditas,
       CAST(ROUND(m.rata) AS INTEGER) AS rata_rata,
       m.terendah, m.tertinggi, m.jumlah_hari
FROM harga_mingguan m
JOIN daerah d USING (kode_daerah)
JOIN komoditas k USING (kode_komoditas)
ORDER BY m.awal_minggu, d.nama, k.nama;
