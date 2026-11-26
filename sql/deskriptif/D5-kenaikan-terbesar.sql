-- D5: sepuluh kenaikan mingguan terbesar
SELECT m.awal_minggu, d.nama AS daerah, k.nama AS komoditas,
       CAST(ROUND(m.rata) AS INTEGER) AS rata_minggu_itu,
       ROUND(m.perubahan_persen, 1) AS kenaikan_persen,
       m.jumlah_hari
FROM harga_mingguan m
JOIN daerah d USING (kode_daerah)
JOIN komoditas k USING (kode_komoditas)
WHERE m.perubahan_persen IS NOT NULL
ORDER BY m.perubahan_persen DESC
LIMIT 10;
