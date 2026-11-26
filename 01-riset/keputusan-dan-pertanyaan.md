# Keputusan dan Pertanyaan Analitik

Status: draf. **Tidak ada wawancara.** Profil dan angka warung di bawah adalah asumsi simulasi, bukan data dari pemilik warung.

## Pengguna
Pemilik warung makan yang berbelanja bahan sendiri, di salah satu dari 12 kabupaten/kota Jawa Tengah yang datanya ada di PIHPS (lihat [rencana-dasbor.md](rencana-dasbor.md)). Contoh simulasi: warung kecil di Tembalang, Kota Semarang.

## Keputusan
**Pemilik warung makan memutuskan jumlah (kg) cabai rawit merah, cabai merah keriting, bawang merah, bawang putih, dan telur ayam yang dibeli di awal minggu (sisanya dibeli bertahap) setiap Minggu sore.**

## Empat pertanyaan

| Jenis | Pertanyaan |
|---|---|
| Deskriptif | Berapa harga rata-rata, terendah, dan tertinggi per kg tiap bahan, per minggu, di daerah pengguna sejak Januari 2025, dan bagaimana dibandingkan 11 daerah lain? |
| Diagnostik | Pada minggu apa harga rata-rata suatu bahan di daerah pengguna naik lebih dari 10% dari minggu sebelumnya, apakah daerah lain naik pada minggu yang sama, dan apakah minggu itu lebih sering berada menjelang hari libur nasional atau hari raya? |
| Prediktif | Berapa kisaran harga per kg tiap bahan di daerah pengguna pada minggu depan? |
| Preskriptif | Berapa kg tiap bahan yang sebaiknya dibeli di awal minggu dan berapa yang ditunda, bila kebutuhan minggu itu X kg per bahan, anggaran paling banyak Rp750.000, dan bahan disimpan paling lama Z hari (X dan Z pada tabel profil simulasi)? |

Satuan keempatnya sama: bahan per kg per minggu per daerah. Perbandingan antar daerah dipakai sebagai konteks; pengguna belum tentu bisa belanja di daerah lain.

## Profil warung simulasi (pengganti wawancara)

| Bahan | X: kebutuhan per minggu (asumsi) | Z: lama simpan (asumsi) | Harga 26 Nov 2026, Kota Semarang | Perkiraan biaya per minggu |
|---|---:|---:|---:|---:|
| Cabai rawit merah | 3 kg | 3 hari | Rp61.250 | Rp183.750 |
| Cabai merah keriting | 2 kg | 3 hari | Rp55.000 | Rp110.000 |
| Bawang merah | 3 kg | 14 hari | Rp31.750 | Rp95.250 |
| Bawang putih | 1,5 kg | 14 hari | Rp36.500 | Rp54.750 |
| Telur ayam ras | 10 kg | 7 hari | Rp24.900 | Rp249.000 |
| **Jumlah** | | | | **Rp692.750** |

Y (anggaran) diasumsikan Rp750.000 per minggu, sedikit di atas perkiraan biaya. Harga dari [sampel PIHPS](../data/sampel/harga_jateng_sampel.csv).

Pembanding dari internet, dibuka 27 November 2026. Angka X, Y, Z **tidak diambil langsung** dari sumber ini:
- [Brilio, 15 September 2023](https://www.brilio.net/ragam/kisah-sukses-warung-ayam-geprek-pertama-di-jogja-gara-gara-pesanan-sepele-dan-bingung-menamai-menu-230915i/per-hari-90-kg-ayam-dan-3-kg-cabai-230915x.html): satu warung ayam geprek besar di Yogyakarta bisa menghabiskan cabai sampai 3 kg per hari, tergantung pesanan. Warung simulasi kami jauh lebih kecil.
- [Skripsi Universitas Brawijaya, 2018](https://repository.ub.ac.id/id/eprint/165663/): umur simpan cabai rawit segar 14 hari pada 25 °C dalam kondisi laboratorium dengan kelembapan terkendali. Kami memakai 3 hari karena kondisi warung tidak terkendali.
- [Hello Sehat](https://hellosehat.com/nutrisi/tips-makan-sehat/cara-menyimpan-bawang-yang-benar/): bawang merah dan bawang putih mentah bisa bertahan sampai 30 hari bila disimpan dengan benar. Kami memakai 14 hari.
- Lama simpan telur 7 hari belum punya sumber yang kami buka.

Keterbatasan: hasil preskriptif dari profil ini hanya contoh cara kerja, bukan saran untuk warung tertentu.

## Uji: apakah tiap jawaban mengubah keputusan?
Penilaian AI, belum diperiksa kelompok.

| Pertanyaan | Mengubah keputusan? | Catatan |
|---|---|---|
| Deskriptif | Tidak langsung | Menunjukkan bahan mana yang harganya cukup bergejolak untuk diatur waktu belinya |
| Diagnostik | Ya, bila polanya berulang | Hanya menguji kebersamaan waktu, tidak membuktikan sebab |
| Prediktif | Ya | Perkiraan naik mendorong beli di awal, perkiraan turun mendorong menunda |
| Preskriptif | Ya | Bergantung pada X, Y, Z yang masih asumsi simulasi |

Catatan dari sampel Kota Semarang, 1 Sep–26 Nov 2026: bawang putih hanya bergerak Rp36.500–Rp36.750, sehingga untuk bahan ini waktu beli hampir tidak berpengaruh pada periode tersebut. Cek dengan data 2025 sebelum memutuskan tetap dipakai.
