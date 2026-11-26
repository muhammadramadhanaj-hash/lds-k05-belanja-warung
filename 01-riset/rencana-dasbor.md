# Rencana Dasbor per Kabupaten/Kota

Status: versi awal ada di [`dashboard/index.html`](../dashboard/index.html) (buka di browser). Isinya ringkasan daerah, banding daerah, dan lonjakan harga tanpa hari libur. Prakiraan dan saran belanja belum dibuat.

Membangun ulang setelah data diperbarui:
```powershell
.\scripts\bangun_dasbor.ps1
```

## Cakupan daerah
PIHPS menyediakan 12 dari 35 kabupaten/kota di Jawa Tengah:

| kode_daerah | Daerah |
|---:|---|
| 38 | Kab. Banyumas |
| 166 | Kab. Boyolali |
| 39 | Kab. Cilacap |
| 158 | Kab. Karanganyar |
| 159 | Kab. Klaten |
| 40 | Kab. Kudus |
| 151 | Kab. Sragen |
| 144 | Kab. Sukoharjo |
| 165 | Kab. Wonogiri |
| 35 | Kota Semarang |
| 36 | Kota Surakarta (Solo) |
| 37 | Kota Tegal |

23 daerah lain tidak ada di PIHPS. Di dasbor ditulis "data tidak tersedia"; harganya tidak diisi dari daerah tetangga. [SiHaTi](https://hargajateng.org/) mencantumkan daftar kabupaten/kota yang lebih lengkap, tetapi ketersediaan nilai, cara ambil, dan izinnya belum diperiksa.

## Isi dasbor
Filter: daerah, bahan, rentang tanggal.

| Halaman | Pertanyaan | Isi | Tahap |
|---|---|---|---|
| Ringkasan daerah | Deskriptif | Harga terakhir; rata-rata, terendah, tertinggi per minggu; grafik tren | Awal |
| Banding daerah | Deskriptif | Peringkat harga 12 daerah pada minggu terpilih | Awal |
| Lonjakan | Diagnostik | Minggu dengan kenaikan di atas 10% dan kedekatannya dengan hari libur | Perlu data libur 2025 dan 2026 |
| Prakiraan | Prediktif | Kisaran harga minggu depan per daerah | Setelah model dibuat |
| Saran belanja | Preskriptif | Jumlah beli awal minggu dari kebutuhan, anggaran, daya simpan | Setelah wawancara dan model |

## Rancangan tabel database (usulan)

| Tabel | Kolom | Kunci |
|---|---|---|
| daerah | kode_daerah, nama | kode_daerah |
| komoditas | kode_komoditas, nama, satuan | kode_komoditas |
| harga | tanggal, kode_daerah, kode_komoditas, harga | tanggal + kode_daerah + kode_komoditas |
| hari_libur | tanggal, nama, jenis | tanggal + nama |

## Memperbarui data
```powershell
.\scripts\ambil_data_pihps.ps1 -Mulai 2025-01-01 -Selesai 2026-11-26 -Keluaran data\mentah\harga_jateng_2025_2026.csv
```
Ganti tanggal `-Selesai` sesuai kebutuhan. Berkas keluaran dengan nama yang sama akan ditimpa.

## Belum diputuskan
- Apakah versi berikutnya tetap satu halaman HTML atau terhubung ke database.
- Cara menandai tanggal yang kosong di suatu daerah.
