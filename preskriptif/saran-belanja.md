# Saran Belanja

Dibuat otomatis oleh `preskriptif/saran_belanja.py`. Jangan diubah manual.

## Batasan (asumsi simulasi, bukan hasil wawancara)

| Bahan | Kebutuhan per minggu | Lama simpan |
|---|---:|---:|
| Cabai Rawit Merah | 3 kg | 3 hari |
| Cabai Merah Keriting | 2 kg | 3 hari |
| Bawang Merah Ukuran Sedang | 3 kg | 14 hari |
| Bawang Putih Ukuran Sedang | 1,5 kg | 14 hari |
| Telur Ayam Ras Segar | 10 kg | 7 hari |

Anggaran paling banyak Rp750.000 per minggu.

## Aturan
1. Bila prediksi harga minggu depan naik lebih dari 2%, beli di awal minggu sebanyak yang tahan disimpan (paling banyak kebutuhan seminggu).
2. Selain itu, beli di awal hanya untuk 2 hari; sisanya pertengahan minggu.
3. Jumlah dibulatkan ke kelipatan 0,25 kg.
4. Bila perkiraan biaya melebihi anggaran, kurangi bahan termahal per kg, bagian pertengahan minggu lebih dulu.

## Saran untuk Kota Semarang, minggu 2026-12-14

| Bahan | Prediksi perubahan | Beli awal minggu | Beli pertengahan minggu | Dikurangi | Perkiraan biaya |
|---|---:|---:|---:|---:|---:|
| Bawang Merah Ukuran Sedang | +0.6% | 0,75 kg | 2,25 kg | 0 kg | Rp92.653 |
| Bawang Putih Ukuran Sedang | +0.0% | 0,5 kg | 1 kg | 0 kg | Rp54.600 |
| Cabai Merah Keriting | +2.9% | 0,75 kg | 1,25 kg | 0 kg | Rp134.407 |
| Cabai Rawit Merah | +6.6% | 1,25 kg | 1,25 kg | 0,5 kg | Rp185.045 |
| Telur Ayam Ras Segar | +0.0% | 2,75 kg | 7,25 kg | 0 kg | Rp272.800 |
| **Total** | | | | | **Rp739.505** (anggaran Rp750.000) |

Saran untuk 12 daerah: [saran-belanja.csv](saran-belanja.csv).

## Uji pada masa data uji (6 Juli sampai 16 November 2026, 20 minggu)

Biaya awal = harga hari pertama minggu itu; biaya pertengahan = rata-rata Rabu sampai Jumat. Jumlah yang dibeli sama di semua strategi, tanpa pemotongan anggaran. Cara belanja warung yang sebenarnya tidak diketahui; "selalu bertahap" dipakai sebagai pembanding.

| Strategi | Kota Semarang, 20 minggu | Selisih dari bertahap | Rata-rata 12 daerah | Selisih dari bertahap |
|---|---:|---:|---:|---:|
| Selalu bertahap | Rp13.145.204 | +0.00% | Rp13.259.077 | +0.00% |
| Selalu maksimum di awal | Rp13.137.688 | -0.06% | Rp13.257.332 | -0.01% |
| Aturan + model (semua bahan) | Rp13.144.517 | -0.01% | Rp13.255.972 | -0.02% |
| Aturan + metode terpilih | Rp13.141.496 | -0.03% | Rp13.256.037 | -0.02% |

Selisih negatif berarti lebih murah.

## Kesimpulan
- Aturan dengan metode terpilih lebih murah daripada belanja bertahap pada rata-rata 12 daerah (-0.02%), dan lebih murah di 8 dari 12 daerah.
- Dibanding selalu membeli maksimum di awal, aturan lebih murah (-0.01%).
- Selisihnya kecil dan hanya dari 20 minggu; angka ini simulasi, bukan penghematan yang sudah terjadi.
- Simulasi tidak memperhitungkan susut atau busuk, ongkos ke pasar, dan beda harga warung dengan harga PIHPS.
