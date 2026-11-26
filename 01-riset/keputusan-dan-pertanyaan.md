# Keputusan dan Pertanyaan Analitik

Status: draf. Pengguna di bawah masih asumsi dan perlu dikonfirmasi lewat wawancara.

## Pengguna
Pemilik warung makan yang berbelanja bahan sendiri, di salah satu dari 12 kabupaten/kota Jawa Tengah yang datanya ada di PIHPS (lihat [rencana-dasbor.md](rencana-dasbor.md)). Wawancara awal disarankan dengan pemilik warung di Tembalang, Kota Semarang.

## Keputusan
**Pemilik warung makan memutuskan jumlah (kg) cabai rawit merah, cabai merah keriting, bawang merah, bawang putih, dan telur ayam yang dibeli di awal minggu (sisanya dibeli bertahap) setiap Minggu sore.**

## Empat pertanyaan

| Jenis | Pertanyaan |
|---|---|
| Deskriptif | Berapa harga rata-rata, terendah, dan tertinggi per kg tiap bahan, per minggu, di daerah pengguna sejak Januari 2025, dan bagaimana dibandingkan 11 daerah lain? |
| Diagnostik | Pada minggu apa harga rata-rata suatu bahan di daerah pengguna naik lebih dari 10% dari minggu sebelumnya, apakah daerah lain naik pada minggu yang sama, dan apakah minggu itu lebih sering berada menjelang hari libur nasional atau hari raya? |
| Prediktif | Berapa kisaran harga per kg tiap bahan di daerah pengguna pada minggu depan? |
| Preskriptif | Berapa kg tiap bahan yang sebaiknya dibeli di awal minggu dan berapa yang ditunda, bila kebutuhan minggu itu `[X]` kg per bahan, anggaran paling banyak Rp`[Y]`, dan bahan disimpan paling lama `[Z]` hari? |

Satuan keempatnya sama: bahan per kg per minggu per daerah. Perbandingan antar daerah dipakai sebagai konteks; pengguna belum tentu bisa belanja di daerah lain.

## Yang harus ditanyakan ke pemilik warung
Sampaikan dulu pemberitahuan: data apa yang dicatat, untuk apa, siapa yang melihat, dan kapan dihapus. Nama dan kontaknya tidak masuk repo.

1. Hari apa memutuskan belanja, dan seberapa sering belanja?
2. Kebutuhan tiap bahan per minggu (X)?
3. Anggaran belanja bahan ini per minggu (Y)?
4. Berapa hari tiap bahan tahan disimpan di warung (Z)?
5. Pernahkah harga naik mendadak mengubah jumlah belanja? Kapan?

## Uji: apakah tiap jawaban mengubah keputusan?
Penilaian AI, belum diperiksa kelompok.

| Pertanyaan | Mengubah keputusan? | Catatan |
|---|---|---|
| Deskriptif | Tidak langsung | Menunjukkan bahan mana yang harganya cukup bergejolak untuk diatur waktu belinya |
| Diagnostik | Ya, bila polanya berulang | Hanya menguji kebersamaan waktu, tidak membuktikan sebab |
| Prediktif | Ya | Perkiraan naik mendorong beli di awal, perkiraan turun mendorong menunda |
| Preskriptif | Ya | Bergantung pada X, Y, Z yang belum ada |

Catatan dari sampel Kota Semarang, 1 Sep–26 Nov 2026: bawang putih hanya bergerak Rp36.500–Rp36.750, sehingga untuk bahan ini waktu beli hampir tidak berpengaruh pada periode tersebut. Cek dengan data 2025 sebelum memutuskan tetap dipakai.
