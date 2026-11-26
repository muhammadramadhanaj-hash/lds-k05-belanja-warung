# Laporan Mutu Data

Data: harga PIHPS 12 kabupaten/kota, 5 bahan, 1 Januari 2025 sampai 26 November 2026. Query ada di [sql/mutu.sql](sql/mutu.sql), hasilnya di [sql/hasil/](sql/hasil/) (berkas `M*.csv`).

Status penanganan: **usulan, perlu disetujui kelompok.**

## Jumlah baris

| Tahap | Baris |
|---|---:|
| `harga_mentah`, sebelum dibersihkan | 29.675 |
| `harga`, sesudah dibersihkan | 29.675 |
| `harga_analisis`, tanpa baris yang ditandai janggal | 29.672 |

| Tabel lain | Baris |
|---|---:|
| daerah | 12 |
| komoditas | 5 |
| kalender | 730 |
| hari_libur | 53 |

## Temuan dan penanganan

| Masalah | Temuan | Penanganan |
|---|---|---|
| Baris ganda (M2) | 0 | Tidak ada tindakan; `bersihkan.sql` tetap menyatukan baris ganda bila muncul |
| Nilai kosong (M3) | 0 di keempat kolom | Tidak ada tindakan |
| Format harga, nol, negatif, rentang tanggal, akhir pekan (M4) | 0 | Tidak ada tindakan |
| Harga di luar Rp5.000 sampai Rp200.000 (M4) | 1 baris | Termasuk dalam lonjakan janggal di bawah |
| Lonjakan sehari yang tidak bertahan (M12) | 3 baris, lihat tabel berikut | Disimpan, ditandai `janggal = 1`, tidak dipakai analisis |
| Lompatan harian di atas 30% (M9) | 80 perubahan, termasuk naik dan turunnya lonjakan janggal | Selain 3 baris di atas, dibiarkan: harga cabai memang bergejolak dan belum ada bukti salah |
| Ejaan nama (M5) | 0 pada data siap muat | Spasi tepi pada nama dari sumber ("Cabai Merah Keriting ", "Kab. Boyolali ") sudah dibuang skrip pengambil data |
| Pengamatan hilang (M6) | 145 dari 29.820: Kota Semarang 50, Kudus 35, Kota Tegal 30, Banyumas 15, Cilacap 10, Wonogiri 5 | Dibiarkan kosong, tidak diisi perkiraan. D4 hanya memakai tanggal yang lengkap di 12 daerah |
| Hari kerja tanpa data sama sekali (M7) | 0 | Tidak ada tindakan |
| Data pada hari libur (M8, M11) | Ada harga pada 43 tanggal libur atau cuti bersama; 97,08% sama persis dengan pengamatan sebelumnya, pada hari kerja biasa 49,7% | Dibiarkan, dengan catatan: kemungkinan harga diteruskan dari hari sebelumnya (dugaan, belum dikonfirmasi ke sumber). G1 diuji ulang tanpa tanggal libur |
| Harga tidak berubah 20 pengamatan atau lebih (M10) | 62 rentang; 49 di antaranya bawang putih. Terpanjang 58 pengamatan (Kota Tegal) | Dibiarkan; belum diketahui apakah harga memang tetap atau tidak diperbarui |
| Minggu tidak penuh | Minggu pertama (mulai 30 Des 2024) dan terakhir (23 Nov 2026) kurang dari 5 hari | Dibiarkan; kolom `jumlah_hari` ditampilkan |

## Baris yang ditandai janggal
Aturan: harga lebih dari 1,8 kali pengamatan sebelum **dan** sesudahnya. Batas 1,8 adalah pilihan kami.

| Tanggal | Daerah | Bahan | Harga (Rp/kg) |
|---|---|---|---:|
| 2025-04-23 | Kab. Banyumas | Cabai Rawit Merah | 258.750 |
| 2025-06-20 | Kab. Cilacap | Cabai Merah Keriting | 57.500 |
| 2026-05-20 | Kab. Wonogiri | Bawang Merah Ukuran Sedang | 143.750 |

Anggota perlu mencocokkan ketiganya dengan situs PIHPS.

## Batas pemeriksaan
Pemeriksaan ini tidak bisa menilai apakah harga survei sesuai dengan harga yang dibayar warung. Berkas `data/sumber/harga.csv` sudah dirapikan oleh skrip pengambil data, jadi bukan salinan mentah dari situs.
