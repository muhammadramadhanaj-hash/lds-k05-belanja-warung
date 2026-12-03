# Hasil Evaluasi Model

Dibuat otomatis oleh `model/latih.py`. Jangan diubah manual.

## Rancangan
- **Target:** harga rata-rata minggu depan, rupiah per kg, per daerah dan bahan.
- **Pemisahan menurut waktu:** latih sampai minggu 29 Juni 2026; uji 6 Juli sampai 16 November 2026 (20 minggu). Data uji tidak dipakai melatih maupun memilih metode.
- **Validasi:** 16 Februari sampai 29 Juni 2026, dipakai memilih model atau pembanding untuk tiap bahan.
- **Pembanding (baseline):** harga minggu depan sama dengan rata-rata minggu ini.
- **Model:** regresi linear atas perubahan log harga. Masukan: perubahan minggu terakhir, jarak dari rata-rata 4 minggu, rata-rata perubahan 12 daerah, ada libur pada minggu yang diprediksi, ada libur pada minggu sesudahnya. Satu model per bahan untuk semua daerah.
- **Metrik:** MAE, rata-rata selisih mutlak prediksi dan kenyataan (Rp/kg).

## Hasil pada data uji (semua daerah)

| Bahan | MAE baseline | MAE model | Selisih model | Daerah yang modelnya lebih baik | MAE validasi (baseline / model) | Dipakai |
|---|---:|---:|---:|---:|---:|---|
| Bawang Merah Ukuran Sedang | 1.002 | 899 | -10.3% | 12 dari 12 | 1.989 / 1.709 | model |
| Bawang Putih Ukuran Sedang | 406 | 424 | +4.4% | 5 dari 12 | 905 / 1.010 | baseline |
| Cabai Merah Keriting | 3.728 | 3.628 | -2.7% | 7 dari 12 | 4.593 / 4.480 | model |
| Cabai Rawit Merah | 3.988 | 4.013 | +0.6% | 5 dari 12 | 7.307 / 6.876 | model |
| Telur Ayam Ras Segar | 562 | 588 | +4.5% | 3 dari 12 | 660 / 672 | baseline |

Selisih negatif berarti kesalahan model lebih kecil.

## Kesimpulan
- **Bawang Merah Ukuran Sedang:** pada data uji model lebih baik daripada pembanding (899 berbanding 1.002). Yang dipakai: model.
- **Bawang Putih Ukuran Sedang:** pada data uji model kalah dari pembanding (424 berbanding 406). Yang dipakai: baseline.
- **Cabai Merah Keriting:** pada data uji model lebih baik daripada pembanding (3.628 berbanding 3.728). Yang dipakai: model.
- **Cabai Rawit Merah:** pada data uji model kalah dari pembanding (4.013 berbanding 3.988). Yang dipakai: model. Pilihan dari masa validasi tidak sejalan dengan hasil uji; pilihan tidak diubah agar data uji tetap murni.
- **Telur Ayam Ras Segar:** pada data uji model kalah dari pembanding (588 berbanding 562). Yang dipakai: baseline.

Rincian per daerah: [hasil/mae-per-daerah.csv](hasil/mae-per-daerah.csv).

## Keterbatasan
- Hanya 20 minggu uji, dan harga antar-daerah bergerak bersamaan sehingga 240 pengamatan per bahan tidak saling bebas.
- Koefisien tidak dilatih ulang selama masa uji.
- Rentang prediksi minggu depan diambil dari persentil 10 dan 90 kesalahan masa latih; cakupannya belum diuji.
- Prediksi minggu depan memakai minggu terakhir pada data, yang bisa belum penuh. Pembaruan mingguan dinilai terpisah di evaluasi-ulang.csv.
