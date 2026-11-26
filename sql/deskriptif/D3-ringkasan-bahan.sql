-- D3: ringkasan dan gejolak tiap bahan, 1 Januari 2025 sampai 26 November 2026
WITH r AS (
    SELECT kode_komoditas, AVG(harga) AS rata, MIN(harga) AS terendah, MAX(harga) AS tertinggi
    FROM harga_analisis GROUP BY kode_komoditas
),
g AS (
    SELECT kode_komoditas,
           AVG(ABS(perubahan_persen)) AS rata_perubahan,
           100.0 * SUM(perubahan_persen > 10) / COUNT(perubahan_persen) AS persen_minggu_naik_10
    FROM harga_mingguan GROUP BY kode_komoditas
)
SELECT k.nama AS komoditas,
       CAST(ROUND(r.rata) AS INTEGER) AS rata_rata,
       r.terendah, r.tertinggi,
       ROUND(g.rata_perubahan, 2) AS rata_perubahan_mingguan_persen,
       ROUND(g.persen_minggu_naik_10, 2) AS persen_minggu_naik_di_atas_10
FROM r
JOIN g USING (kode_komoditas)
JOIN komoditas k USING (kode_komoditas)
ORDER BY rata_perubahan_mingguan_persen DESC;
