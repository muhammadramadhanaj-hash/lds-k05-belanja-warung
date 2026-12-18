# Kenapa Kami (final)

Pertanyaan: mengapa perlu sistem database kelompok, padahal sudah ada spreadsheet dan dasbor siap pakai?

**Jawaban singkat:** untuk pemilik warung yang membeli cabai dalam jumlah cukup besar, sistem ini menyatukan riwayat harga 12 daerah, kisaran harga minggu depan, dan daftar belanja sesuai anggaran dalam satu halaman. Sistem ini **belum terbukti menghemat biaya**, dan untuk sebagian bahan melihat harga hari ini di PIHPS sama baiknya.

Tanggal cek biaya dan rating: **14 Desember 2026**.

## Perbandingan alternatif

| Alternatif | Biaya | Kelebihan | Kelemahan dan celah |
|---|---|---|---|
| Tetap manual: tanya harga di pasar dan mengandalkan ingatan | Tanpa biaya aplikasi (asumsi) | Tidak perlu alat baru, harga persis dari pedagang langganan | Riwayat harga bergantung pada ingatan (asumsi, belum diuji lewat wawancara) |
| [PIHPS Nasional](https://www.bi.go.id/hargapangan/) dan aplikasi [Harga Pangan Nasional](https://play.google.com/store/apps/details?id=com.pihps.hargapangan&hl=id) | Situs terbuka tanpa login; aplikasi di Google Play | Data resmi harian, rating 3,7 dari 321 ulasan | Pada tabel harga tidak terlihat saran belanja. Ulasan 23 Des 2021 mengeluhkan data hari kerja sering terlambat; ulasan 11 Jul 2022 menilai harga berbeda dari lapangan. Aplikasi terakhir diperbarui 22 Sep 2023 |
| Google Sheets dengan data unduhan PIHPS | [Google Workspace](https://workspace.google.com/pricing?hl=id) Starter US$7 per pengguna per bulan (promo pelanggan baru US$4,20); paket Base US$2,50. Biaya akun Google pribadi tidak tercantum di halaman itu | Fleksibel, mudah dibagikan | Data harus diunduh dan ditempel berulang; rumus prakiraan dibuat sendiri (penilaian kami) |
| [majoo, paket Starter](https://majoo.id/harga) | Rp249.000 per outlet per bulan, belum termasuk PPN | Kasir, stok, laporan dalam satu aplikasi | Halaman harga tidak menyebut prakiraan harga pasar |

Bukti ulasan: [tangkapan layar 27 November 2026](00-admin/bukti/pihps-app-ulasan-2026-11-27.jpg) (diambil dengan bantuan AI, nama pengulas disamarkan; saat itu 320 ulasan). Harga majoo: [tangkapan layar 27 November 2026](00-admin/bukti/majoo-harga-2026-11-27.jpg), angkanya sama pada 14 Desember. Ulasan yang dikutip sudah lama, jadi belum tentu mencerminkan kondisi sekarang.

## Biaya sistem kami

| Pos | Biaya |
|---|---|
| Data harga PIHPS | Diambil tanpa kunci API dan tanpa bayar. Izin pemakaian ulang tidak kami temukan di situsnya |
| Perangkat lunak | Python dan SQLite, tanpa biaya lisensi |
| Jadwal GitHub Actions | Repo privat memakai kuota bulanan yang termasuk dalam paket akun ([dokumentasi](https://docs.github.com/en/billing/concepts/product-billing/github-actions)). Tiga jalan pertama selesai dalam 1 sampai 3 menit |
| Bantuan AI untuk membangun | [Claude Pro](https://claude.com/pricing) US$20 per bulan (US$17 bila bayar tahunan), belum termasuk pajak. Bukan biaya menjalankan sistem |
| Waktu anggota | Memeriksa log tiap Senin dan mencocokkan memo. Belum diukur |

## Bukti dari sistem (3 sampai 18 Desember 2026)

Masa bukti ini baru 16 hari, lebih pendek daripada empat minggu yang diharapkan.

**Pembaruan data** ([log](log/pembaruan.md)): data bertambah dari 26 November menjadi 17 Desember (pembaruan manual 18 Desember menambah 255 baris). Jalan terjadwal terbukti dua kali: Senin 7 Desember (sekitar 5 jam terlambat dari jadwal 06.00 WIB) dan Senin 14 Desember (sekitar 11,5 jam terlambat, tidak ada data baru karena sudah diambil manual paginya). Jalan lain dipicu manual. Belum ada peringatan mutu pada data asli; penolakan data ganda dan harga tidak wajar hanya diuji pada salinan repo.

**Evaluasi ulang model** ([berkas](model/evaluasi-ulang.csv)), rata-rata 12 daerah, MAE dalam Rp/kg (model / pembanding "harga sama dengan minggu ini"):

| Bahan | Minggu 30 Nov | Minggu 7 Des | Hasil |
|---|---:|---:|---|
| Cabai merah keriting | 1.820 / 1.983 | 7.344 / 8.801 | Model lebih baik dua minggu |
| Telur ayam | 1.434 / 1.580 | 467 / 856 | Model lebih baik dua minggu |
| Cabai rawit merah | 3.922 / 2.868 | 7.803 / 9.693 | Satu kalah, satu menang |
| Bawang merah | 541 / 526 | 597 / 457 | Kalah dua minggu, dilatih ulang |
| Bawang putih | 162 / 79 | 118 / 83 | Kalah dua minggu, dilatih ulang |

Dua minggu terlalu sedikit untuk menyimpulkan model mana yang lebih baik. Hasil telur berlawanan dengan uji 20 minggu di TK3, saat model telur kalah.

**Memo yang diuji kenyataan.** Memo minggu 7 sampai 11 Desember untuk Kota Semarang, dibuat dari data sampai 3 Desember:

| Bahan | Perkiraan | Kisaran | Kenyataan (rata-rata) | Dalam kisaran? |
|---|---:|---:|---:|---|
| Cabai merah keriting | 56.497 | 48.330 sampai 66.760 | 66.000 | Ya |
| Cabai rawit merah | 62.443 | 53.658 sampai 74.394 | 71.650 | Ya |
| Bawang merah | 31.241 | 29.312 sampai 33.399 | 30.750 | Ya |
| Bawang putih | 36.500 | 35.438 sampai 37.340 | 36.400 | Ya |
| Telur ayam | 26.250 | 25.387 sampai 27.172 | 27.280 | Tidak |

Untuk cabai, perkiraan tunggalnya meleset lebih dari Rp9.000 per kg walau kenyataan masih di dalam kisaran. Pemilik warung sebaiknya membaca kisarannya, bukan satu angkanya.

## Alasan sistem kami dibuat

Pada sampel PIHPS Kota Semarang (1 September sampai 26 November 2026), cabai merah keriting bergerak antara Rp31.000 dan Rp69.500 per kg, sedangkan bawang putih hanya Rp36.500 sampai Rp36.750 ([sampel](data/sampel/harga_semarang_sampel.csv)).

Bukti dari query TK2 (1 Januari 2025 sampai 26 November 2026, 12 daerah):
- [D3](sql/hasil/D3-ringkasan-bahan.csv): perubahan mingguan rata-rata cabai rawit merah 12,31% dan cabai merah keriting 10,07%; telur 2,26% dan bawang putih 1,58%.
- [D4](sql/hasil/D4-peringkat-daerah.csv): cabai merah keriting di Banyumas rata-rata 18,58% di atas rata-rata daerah, di Sragen 11,22% di bawah.
- [G2](sql/hasil/G2-naik-serentak.csv): saat cabai rawit merah di satu daerah naik di atas 10%, 74,89% daerah lain ikut naik pada minggu yang sama; saat tidak, 7,35%.
- [G1](sql/hasil/G1-menjelang-libur.csv): dugaan bahwa kenaikan lebih sering menjelang libur **tidak didukung** untuk cabai dan bawang merah. Sistem tidak boleh memberi saran hanya berdasarkan kalender libur.

Pada halaman pembanding yang kami lihat, analisis seperti G1 dan G2, kisaran harga minggu depan, dan daftar belanja sesuai anggaran tidak ditampilkan. Kami belum memeriksa semua menunya.

**Penghematan:** pada simulasi 20 minggu, aturan belanja kami hanya 0,02% lebih murah daripada belanja bertahap (rata-rata 12 daerah) ([hasil uji](preskriptif/saran-belanja.md)). Selisih sekecil ini tidak cukup untuk menyatakan sistem menghemat biaya.

## Kapan alternatif lebih baik

- **Hanya ingin tahu harga hari ini:** PIHPS sudah cukup.
- **Bahan yang dipakai hanya bawang atau telur:** perubahan mingguannya kecil (D3), dan pada dua minggu terakhir model bawang merah dan bawang putih kalah dari sekadar memakai harga minggu ini.
- **Tujuan utamanya menekan biaya:** hasil simulasi belum menunjukkan penghematan berarti dibanding membeli bertahap.
- **Warung memakai bahan sangat sedikit** (misalnya di bawah 1 kg cabai per minggu): selisih harga lebih kecil daripada waktu untuk mencatat. Ambang ini perkiraan kami.
- **Bahan tidak bisa disimpan:** waktu beli tidak bisa digeser.
- **Perlu pencatatan penjualan dan stok:** aplikasi kasir seperti majoo lebih cocok; sistem kami tidak mencatat itu.
- **Daerahnya di luar 12 kabupaten/kota PIHPS:** kami tidak punya datanya.
- **Pedagang langganan punya harga sendiri:** harga PIHPS adalah rata-rata pasar, jadi tanya langsung lebih tepat.

## Batas yang belum selesai

- Kebutuhan, lama simpan, dan anggaran warung adalah asumsi simulasi. Belum ada wawancara atau uji dengan pemilik warung.
- Centang pemeriksaan di [LOG-AI.md](LOG-AI.md) diisi sesudah pekerjaan selesai; belum semuanya disertai nama pemeriksa atau bukti.
- README belum diuji orang di luar kelompok.
