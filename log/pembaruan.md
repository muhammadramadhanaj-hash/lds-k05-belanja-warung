# Log Pembaruan Data

Satu baris per jalannya `etl/perbarui.py`. Jangan diubah selain menambah catatan tindakan.
MAE: rata-rata lima bahan pada minggu terbaru yang dinilai (model / pembanding), Rp/kg.

| waktu (WIB) | baris baru | direvisi | ganda | kosong | MAE model / pembanding | status |
|---|---:|---:|---:|---:|---|---|
| 2026-12-04 01.07 | 305 | 1 | 0 | 1.0% | - | OK; 1 harga lama direvisi sumber; data sampai 2026-12-03 |
| 2026-12-04 01.07 | 0 | 0 | 0 | 1.5% | - | OK, tidak ada data baru |
| 2026-12-04 01.33 | 0 | 0 | 0 | 1.5% | - | OK, tidak ada data baru |
| 2026-12-07 11.08 | 60 | 0 | 0 | 1.4% | 1.576 / 1.407 (minggu 2026-11-30) | OK; data sampai 2026-12-04 |
| 2026-12-14 11.19 | 290 | 0 | 0 | 2.1% | 3.266 / 3.978 (minggu 2026-12-07) | OK; data sampai 2026-12-11 |
| 2026-12-14 17.34 | 0 | 0 | 0 | 3.0% | 3.266 / 3.978 (minggu 2026-12-07) | OK, tidak ada data baru |
| 2026-12-18 22.02 | 255 | 0 | 0 | 0.6% | 3.266 / 3.978 (minggu 2026-12-07) | OK; data sampai 2026-12-17 |
| 2026-12-21 08.55 | 55 | 0 | 0 | 0.7% | 4.319 / 4.241 (minggu 2026-12-14) | OK; data sampai 2026-12-18 |
| 2026-12-28 09.43 | 0 | 0 | 0 | 8.9% | - | PERINGATAN: sel kosong 8.9% (batas 5%); data tidak dimuat |
