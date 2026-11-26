-- Aturan pembersihan: spasi dirapikan, baris ganda disatukan,
-- harga kosong atau bukan bilangan bulat positif tidak dimuat.
-- Nilai ekstrem TIDAK dibuang; hanya dilaporkan di laporan mutu data.
INSERT INTO harga (tanggal, kode_daerah, kode_komoditas, harga)
SELECT DISTINCT
       trim(tanggal),
       CAST(trim(kode_daerah) AS INTEGER),
       trim(kode_komoditas),
       CAST(trim(harga) AS INTEGER)
FROM harga_mentah
WHERE trim(harga) <> ''
  AND trim(harga) NOT GLOB '*[^0-9]*'
  AND CAST(trim(harga) AS INTEGER) > 0;

-- Lonjakan sehari yang tidak bertahan: harga lebih dari 1,8 kali pengamatan
-- sebelum DAN sesudahnya pada deret yang sama. Baris disimpan, hanya ditandai.
WITH u AS (
    SELECT rowid AS id, harga,
           LAG(harga)  OVER w AS sebelum,
           LEAD(harga) OVER w AS sesudah
    FROM harga
    WINDOW w AS (PARTITION BY kode_daerah, kode_komoditas ORDER BY tanggal)
)
UPDATE harga SET janggal = 1
WHERE rowid IN (SELECT id FROM u WHERE harga > 1.8 * sebelum AND harga > 1.8 * sesudah);
