# Kamus Data

Sumber: PIHPS Nasional, Bank Indonesia, https://www.bi.go.id/hargapangan/ (pasar tradisional, Jawa Tengah). Diambil 27 November 2026.

| Berkas | Isi |
|---|---|
| `data/sampel/harga_jateng_sampel.csv` | **Sampel utama.** 3.765 baris, 12 daerah, 5 komoditas, 1 September sampai 26 November 2026 (63 tanggal) |
| `data/sampel/harga_semarang_sampel.csv` | Sampel awal Kota Semarang, 315 baris. Kolomnya `kota`, tanpa `kode_daerah` |
| `data/mentah/harga_jateng_2025_2026.csv` | 29.675 baris, sejak 1 Januari 2025. Tidak di-commit |

## Kolom `harga_jateng_sampel.csv`

| kolom | tipe | arti | contoh |
|---|---|---|---|
| tanggal | tanggal | tanggal harga (YYYY-MM-DD) | 2026-09-01 |
| kode_komoditas | teks | kode komoditas yang dipakai situs PIHPS | com_14 |
| nama_komoditas | teks | nama komoditas dan kualitasnya | Cabai Merah Keriting |
| harga | bilangan bulat | harga eceran rata-rata daerah, rupiah per satuan | 31000 |
| satuan | teks | satuan harga | kg |
| kode_daerah | bilangan bulat | kode kabupaten/kota di situs PIHPS | 35 |
| daerah | teks | nama kabupaten/kota | Kota Semarang |

## Kode komoditas

| kode | nama |
|---|---|
| com_10 | Telur Ayam Ras Segar |
| com_11 | Bawang Merah Ukuran Sedang |
| com_12 | Bawang Putih Ukuran Sedang |
| com_14 | Cabai Merah Keriting |
| com_16 | Cabai Rawit Merah |

Kode daerah: lihat [rencana-dasbor.md](01-riset/rencana-dasbor.md).

## Perubahan dari sumber
- Tabel sumber berbentuk lebar (satu kolom per tanggal); diubah menjadi satu baris per tanggal, komoditas, dan daerah.
- Pemisah ribuan dibuang; format tanggal diubah.
- Spasi di awal atau akhir nama dibuang.
- Kolom `satuan`, `kode_daerah`, dan `daerah` ditambahkan dari keterangan dan filter sumber.
- Sel tanpa harga tidak dibuat barisnya. Pada sampel utama, Kota Tegal berisi 60 dari 63 tanggal untuk tiap komoditas (kosong: 19, 23, dan 25 November 2026).
- Data penuh mencakup 497 tanggal (15.570 baris bertanggal 2025). Tiap pasangan daerah dan komoditas berisi 487 sampai 497 tanggal, jadi tanggal kosong perlu ditangani sebelum pemodelan.

## Pemeriksaan otomatis (27 November 2026)
- Sampel dan data penuh: 0 duplikat pada pasangan tanggal, komoditas, daerah; 0 harga nol atau kosong.
- Baris Kota Semarang pada sampel utama sama persis dengan sampel awal (315 baris).
- Nilai pada sampel utama sama dengan nilai pada data penuh.

Kolom dibuang karena data pribadi: tidak ada.
