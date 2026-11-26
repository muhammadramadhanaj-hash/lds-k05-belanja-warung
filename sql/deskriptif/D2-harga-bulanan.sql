-- D2: rata-rata harga per bulan tiap bahan (semua daerah PIHPS)
SELECT substr(h.tanggal, 1, 7) AS bulan, k.nama AS komoditas,
       CAST(ROUND(AVG(h.harga)) AS INTEGER) AS rata_rata,
       COUNT(*) AS jumlah_pengamatan
FROM harga_analisis h
JOIN komoditas k USING (kode_komoditas)
GROUP BY bulan, k.nama
ORDER BY k.nama, bulan;
