-- G2: saat satu daerah naik di atas 10%, apakah daerah lain juga naik pada minggu yang sama?
-- Dibandingkan: proporsi daerah lain yang naik >10% ketika daerah acuan naik >10% dan ketika tidak.
WITH pasangan AS (
    SELECT a.kode_komoditas,
           CASE WHEN a.perubahan_persen > 10 THEN 'Daerah acuan naik >10%'
                ELSE 'Daerah acuan tidak naik >10%' END AS kelompok,
           b.perubahan_persen > 10 AS daerah_lain_naik
    FROM harga_mingguan a
    JOIN harga_mingguan b
      ON b.awal_minggu = a.awal_minggu
     AND b.kode_komoditas = a.kode_komoditas
     AND b.kode_daerah <> a.kode_daerah
    WHERE a.perubahan_persen IS NOT NULL AND b.perubahan_persen IS NOT NULL
)
SELECT k.nama AS komoditas, p.kelompok,
       COUNT(*) AS pasangan_dibandingkan,
       ROUND(100.0 * SUM(p.daerah_lain_naik) / COUNT(*), 2) AS persen_daerah_lain_naik
FROM pasangan p JOIN komoditas k USING (kode_komoditas)
GROUP BY k.nama, p.kelompok
ORDER BY k.nama, p.kelompok;
