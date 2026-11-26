# Kenapa Kami (v1)

Pertanyaan: mengapa perlu sistem database kelompok, padahal sudah ada spreadsheet dan dasbor siap pakai?

Tanggal cek semua harga dan ulasan: 27 November 2026.

| Alternatif | Biaya | Kelebihan | Kelemahan dan celah |
|---|---|---|---|
| Tetap manual: tanya harga di pasar dan mengandalkan ingatan | Tanpa biaya aplikasi (asumsi) | Tidak perlu alat baru, harga persis dari pedagang langganan | Riwayat harga bergantung pada ingatan (asumsi, uji lewat wawancara) |
| [PIHPS Nasional](https://www.bi.go.id/hargapangan/) dan aplikasi [Harga Pangan Nasional](https://play.google.com/store/apps/details?id=com.pihps.hargapangan&hl=id) | Situs terbuka tanpa login; aplikasi tersedia lewat tombol Instal di Google Play | Data resmi harian, rating 3,7 dari 320 ulasan | Pada tabel harga tidak terlihat saran belanja. Ulasan 23 Des 2021 mengeluhkan data hari kerja sering terlambat; ulasan 11 Jul 2022 menilai harga berbeda dari lapangan. Aplikasi terakhir diperbarui 22 Sep 2023 |
| Google Sheets dengan data unduhan PIHPS | Google Workspace Business Starter: US$7 per pengguna per bulan (promo pelanggan baru US$4,20), [halaman harga](https://workspace.google.com/pricing?hl=id), dicek 27 November 2026. Biaya akun Google pribadi tidak tercantum di halaman itu | Fleksibel, mudah dibagikan | Data harus diunduh dan ditempel berulang; rumus prakiraan dibuat sendiri (penilaian kami) |
| [majoo, paket Starter](https://majoo.id/harga) | Rp249.000 per outlet per bulan, belum termasuk PPN | Kasir, stok, laporan dalam satu aplikasi | Halaman harga tidak menyebut prakiraan harga pasar |

Bukti ulasan: [tangkapan layar 27 November 2026](00-admin/bukti/pihps-app-ulasan-2026-11-27.jpg) (diambil dengan bantuan AI, nama pengulas disamarkan). Pada bagian ulasan ponsel tertulis 3,6 dari 317 ulasan. Harga majoo: [tangkapan layar](00-admin/bukti/majoo-harga-2026-11-27.jpg). Ulasan tersebut sudah lama, jadi belum tentu mencerminkan kondisi sekarang.

## Alasan sistem kami dibuat
Pada sampel PIHPS Kota Semarang (1 Sep–26 Nov 2026, 63 hari berisi data):

| Bahan | Terendah (Rp/kg) | Tertinggi (Rp/kg) |
|---|---:|---:|
| Cabai merah keriting | 31.000 | 69.500 |
| Cabai rawit merah | 56.000 | 76.250 |
| Bawang merah | 26.250 | 32.250 |
| Telur ayam ras | 24.500 | 26.900 |
| Bawang putih | 36.500 | 36.750 |

Cabai merah keriting naik dari Rp33.500 (4 Sep) ke Rp44.500 (7 Sep), sekitar 33% dalam satu hari kerja. Sumber: `data/sampel/harga_semarang_sampel.csv`.

Angka di atas khusus Kota Semarang. Data 12 daerah ada di `data/sampel/harga_jateng_sampel.csv`; rencana dasbornya di `01-riset/rencana-dasbor.md`.

Perubahan sebesar itu membuat waktu dan jumlah beli layak dipertimbangkan. Rancangan kami menyatukan riwayat harga dengan kebutuhan, anggaran, dan daya simpan warung. Manfaatnya belum teruji.

## Kapan alternatif lebih baik
- Warung memakai bahan sangat sedikit (misalnya di bawah 1 kg cabai per minggu), sehingga selisih harga lebih kecil daripada waktu yang dipakai untuk mencatat. Ambang ini perkiraan kami.
- Bahan harus dibeli harian karena tidak bisa disimpan, sehingga waktu beli tidak bisa digeser.
- Bahan yang harganya hampir tetap, seperti bawang putih pada periode sampel.
- Pengguna hanya ingin melihat harga hari ini: PIHPS sudah cukup.
