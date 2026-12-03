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

## Data sumber database (`data/sumber/`, TK2)

| Berkas | Kolom | tipe | arti | contoh |
|---|---|---|---|---|
| daerah.csv | kode_daerah | bilangan bulat | kode kabupaten/kota PIHPS | 35 |
| daerah.csv | nama | teks | nama kabupaten/kota | Kota Semarang |
| komoditas.csv | kode_komoditas | teks | kode komoditas PIHPS | com_14 |
| komoditas.csv | nama | teks | nama bahan | Cabai Merah Keriting |
| komoditas.csv | satuan | teks | satuan harga | kg |
| harga.csv | tanggal, kode_daerah, kode_komoditas | | rujukan ke tanggal, daerah, bahan | 2026-09-01, 35, com_14 |
| harga.csv | harga | bilangan bulat | rupiah per kg | 31000 |
| hari_libur.csv | tanggal | tanggal | tanggal libur | 2026-03-21 |
| hari_libur.csv | jenis | teks | `libur_nasional` atau `cuti_bersama` | libur_nasional |
| hari_libur.csv | nama | teks | nama hari libur (dipendekkan) | Idul Fitri |

Kolom yang dibuat database:

| Tabel.kolom | arti |
|---|---|
| kalender.tanggal | setiap tanggal 2025 dan 2026 |
| kalender.awal_minggu | tanggal hari Senin minggu itu |
| harga.janggal | 1 bila lonjakan sehari yang tidak bertahan, selain itu 0 |

`hari_libur.csv` diketik dari siaran pers Kemenko PMK, dibuka 27 November 2026:
[2025](https://www.kemenkopmk.go.id/pemerintah-tetapkan-hari-libur-nasional-dan-cuti-bersama-tahun-2025),
[tambahan cuti 18 Agustus 2025](https://www.kemenkopmk.go.id/pemerintah-tetapkan-cuti-bersama-18-agustus-2025-untuk-peringatan-hut-ke-80-ri),
[2026](https://www.kemenkopmk.go.id/pemerintah-tetapkan-17-hari-libur-nasional-dan-8-hari-cuti-bersama-tahun-2026).
Daftar 2027 (26 baris) ditambahkan pada tugas besar dari [siaran pers 2027](https://www.kemenkopmk.go.id/index.php/node/6444) yang dibuka 27 November 2026.

## Tabel hasil model dan saran (TK3)

| Tabel | Kolom | arti | Dibuat oleh |
|---|---|---|---|
| prediksi_uji | awal_minggu, kode_daerah, kode_komoditas, harga_minggu_sebelumnya, aktual, baseline, model | prediksi pada masa uji, Rp/kg | model/latih.py |
| pilihan_metode | kode_komoditas, mae_validasi_baseline, mae_validasi_model, dipakai | metode terpilih dari masa validasi | model/latih.py |
| evaluasi | kode_komoditas, kode_daerah (kosong = semua), jumlah_minggu, mae_baseline, mae_model | MAE pada masa uji | model/latih.py |
| prediksi_depan | awal_minggu, kode_daerah, kode_komoditas, harga_terakhir, prediksi, batas_bawah, batas_atas, metode | prediksi minggu depan | model/latih.py |
| saran | awal_minggu, kode_daerah, kode_komoditas, beli_awal_kg, beli_tunda_kg, dikurangi_kg, harga_awal, harga_tunda, perubahan_persen, total_daerah, anggaran | saran belanja | preskriptif/saran_belanja.py |
| simulasi | kode_daerah, strategi, total_biaya | biaya belanja 20 minggu uji | preskriptif/saran_belanja.py |
| evaluasi_ulang | awal_minggu, kode_komoditas, jumlah_daerah, mae_model, mae_baseline, koefisien_dilatih_sampai, catatan | penilaian pada minggu yang baru masuk | model/evaluasi_ulang.py |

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
