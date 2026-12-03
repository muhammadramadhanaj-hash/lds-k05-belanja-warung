# Kenapa Kami (v3)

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

## Perubahan v2
- **Bukti dari query TK2** (1 Januari 2025 sampai 26 November 2026, 12 daerah):
  - [D3](sql/hasil/D3-ringkasan-bahan.csv): perubahan mingguan rata-rata cabai rawit merah 12,31% dan cabai merah keriting 10,07%, sedangkan telur 2,26% dan bawang putih 1,58%.
  - [D4](sql/hasil/D4-peringkat-daerah.csv): cabai merah keriting di Banyumas rata-rata 18,58% di atas rata-rata daerah, di Sragen 11,22% di bawah.
  - [G2](sql/hasil/G2-naik-serentak.csv): saat cabai rawit merah di satu daerah naik di atas 10%, 74,89% daerah lain ikut naik pada minggu yang sama; saat tidak, 7,35%.
  - [G1](sql/hasil/G1-menjelang-libur.csv): dugaan bahwa kenaikan lebih sering menjelang libur **tidak didukung** untuk cabai dan bawang merah. Sistem kami tidak boleh memberi saran hanya berdasarkan kalender libur.
- Pada halaman pembanding yang kami lihat untuk v1, analisis seperti G1 dan G2 tidak tersedia. Kami belum memeriksa semua menunya.
- Cek ulang 27 November 2026: majoo Starter tetap Rp249.000 per outlet per bulan; Google Play tetap 3,7 dari 320 ulasan. Harga Google Sheets masih belum dicek.

## Perubahan v3
- **Prediksi** ([hasil evaluasi](model/hasil-evaluasi.md), uji 6 Juli sampai 16 November 2026): model lebih baik daripada pembanding "sama dengan minggu ini" pada bawang merah (MAE Rp899 berbanding Rp1.002) dan cabai merah keriting (Rp3.627 berbanding Rp3.728). Model **kalah** pada cabai rawit merah (Rp4.013 berbanding Rp3.988), bawang putih (Rp424 berbanding Rp406), dan telur (Rp588 berbanding Rp562).
- **Saran belanja** ([hasil uji](preskriptif/saran-belanja.md)): pada simulasi 20 minggu, aturan kami hanya 0,02% lebih murah daripada belanja bertahap (rata-rata 12 daerah). Selisih sekecil ini **tidak cukup** untuk menyatakan sistem menghemat biaya.
- Yang sekarang bisa diberikan sistem: kisaran harga minggu depan dan jumlah beli dalam batas anggaran. Pada halaman pembanding yang kami lihat, keduanya tidak ditampilkan; kami belum memeriksa semua menunya.
- Biaya alternatif terakhir dicek 27 November 2026, hari yang sama dengan v2. Biaya Google Workspace sudah dicek; biaya akun Google pribadi belum.

## Catatan tugas besar, minggu 1 (4 Desember 2026)
- Pembaruan data dijalankan manual dua kali di laptop dan sekali lewat GitHub Actions ([log](log/pembaruan.md)); jalan terjadwal belum terbukti.
- Belum ada minggu baru yang penuh untuk dinilai ulang.
- Biaya alternatif belum dicek ulang untuk versi final.

## Kapan alternatif lebih baik
- Hanya ingin perkiraan harga cabai rawit, bawang putih, atau telur: memakai harga minggu ini dari PIHPS sama baiknya atau lebih baik daripada model kami.
- Tujuan utamanya menekan biaya belanja: hasil simulasi belum menunjukkan penghematan berarti dibanding kebiasaan membeli bertahap.
- Bahan yang dipakai warung hanya telur atau bawang putih. Perubahan mingguannya kecil (D3), sehingga melihat harga hari ini di PIHPS sudah cukup.
- Warung memakai bahan sangat sedikit (misalnya di bawah 1 kg cabai per minggu), sehingga selisih harga lebih kecil daripada waktu yang dipakai untuk mencatat. Ambang ini perkiraan kami.
- Bahan harus dibeli harian karena tidak bisa disimpan, sehingga waktu beli tidak bisa digeser.
- Bahan yang harganya hampir tetap, seperti bawang putih pada periode sampel.
- Pengguna hanya ingin melihat harga hari ini: PIHPS sudah cukup.
