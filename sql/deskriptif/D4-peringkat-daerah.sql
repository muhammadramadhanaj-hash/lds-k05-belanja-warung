-- D4: peringkat daerah per bahan. Hanya tanggal ketika ke-12 daerah punya data,
-- supaya daerah dengan tanggal kosong dibandingkan secara adil.
WITH lengkap AS (
    SELECT tanggal, kode_komoditas FROM harga_analisis
    GROUP BY tanggal, kode_komoditas
    HAVING COUNT(*) = (SELECT COUNT(*) FROM daerah)
),
r AS (
    SELECT h.kode_komoditas, h.kode_daerah, AVG(h.harga) AS rata, COUNT(*) AS jumlah_hari
    FROM harga_analisis h JOIN lengkap USING (tanggal, kode_komoditas)
    GROUP BY h.kode_komoditas, h.kode_daerah
)
SELECT k.nama AS komoditas,
       RANK() OVER (PARTITION BY r.kode_komoditas ORDER BY r.rata DESC) AS peringkat_termahal,
       d.nama AS daerah,
       CAST(ROUND(r.rata) AS INTEGER) AS rata_rata,
       ROUND(100.0 * (r.rata / AVG(r.rata) OVER (PARTITION BY r.kode_komoditas) - 1), 2) AS selisih_dari_rata_daerah_persen,
       r.jumlah_hari
FROM r
JOIN daerah d USING (kode_daerah)
JOIN komoditas k USING (kode_komoditas)
ORDER BY k.nama, peringkat_termahal;
