# Log AI

Bagian "Dicek manusia" hanya diisi anggota setelah benar-benar memeriksa. Centang diisi Muhammad Ramadhan; tulisan nama di belakang centang ditambahkan dengan bantuan AI atas permintaannya (14 Des 2026).

## 18 Des 2026, Kelompok 5: pembaruan data dan memo minggu 21-27 Desember
- Perintah: "Ya, perbarui" (data dan memo basi sejak 11 Desember).
- Hasil: pembaruan data dijalankan manual di GitHub Actions (255 baris baru, data sampai 17 Desember); `memo-keputusan.pdf`, `laporan.pdf`, `slide.pdf` dibuat ulang; angka di README dan `KENAPA-KAMI.md` disesuaikan.
- Pemeriksaan otomatis oleh AI: angka memo sama dengan halaman dasbor yang dirujuknya. Harga cabai merah keriting Kota Semarang naik 33,8% pada minggu yang belum penuh (data sampai Kamis).
- Dicek manusia: `[ ] baca ulang memo`

## 14 Des 2026, Kelompok 5: pemeriksaan terhadap brief
- Perintah: cek TK1 sampai tugas besar terhadap brief, lalu perbaiki yang salah.
- Hasil: rujukan halaman dasbor di `memo-keputusan.pdf` diperbarui; catatan basi di README dan `KENAPA-KAMI.md` dibetulkan; `CLAUDE.md` tanpa label draf dan struktur foldernya dilengkapi.
- Pemeriksaan otomatis oleh AI: berkas wajib tiap rilis ada; `tugas-2` dan `tugas-3` dibangun ulang dari nol; angka memo sama dengan dasbor.
- Dicek manusia: `[ ] baca ulang memo`

## 14 Des 2026, Kelompok 5: dasbor online
- Perintah: dasbor bisa diakses tanpa laptop menyala dan lewat HP; repo publik disetujui pengguna.
- Hasil: repo publik `buku-dapur-warung-kelompok-5` (semula `dapur-warung`, diganti atas permintaan pengguna) berisi `index.html` (hasil ekspor dasbor) dan README, dengan GitHub Pages.
- Pemeriksaan otomatis oleh AI: berkas yang diunggah tidak memuat nama anggota, NIM, email, token, atau path laptop.
- Dicek manusia: `[ ] buka alamatnya di HP`

## 14 Des 2026, Kelompok 5: dua fitur masuk laporan dan slide
- Perintah: "Ya, tambahkan".
- Hasil: `laporan.pdf` dan `slide.pdf` (13 halaman) memuat modal per porsi dan rapor perkiraan; pembagian bicara di slide tetap usulan AI.
- Pemeriksaan otomatis oleh AI: angka modal per porsi dan rapor sama dengan dasbor.
- Dicek manusia: `[x] baca dua slide baru (Ramadhan)` `[x] ganti resep contoh bila perlu (Ramadhan)`

## 14 Des 2026, Kelompok 5: dasbor menyala otomatis
- Perintah: buat dasbor bisa menyala terus.
- Hasil: `scripts/pasang_otomatis.py`, dipasang di laptop anggota (berkas `Dasbor Warung.cmd` di folder Startup Windows); `dasbor/app.py` bisa jalan tanpa jendela.
- Pemeriksaan otomatis oleh AI: dasbor tetap terbuka setelah terminal ditutup. Sesudah laptop dinyalakan ulang (14 Des 23.38), dasbor menyala sendiri pukul 23.39.
- Dicek manusia: `[x] hidupkan ulang laptop lalu buka alamatnya (Ramadhan)`

## 14 Des 2026, Kelompok 5: tampilan baru dan dua fitur
- Perintah: buat banyak perbedaan dengan dasbor kelompok lain, lebih bagus, dan tambah dua fitur.
- Hasil: tema buku dapur, urutan halaman Harga, Daerah, Belanja, Modal per porsi, Perkiraan (urutan dipilih pengguna), peta blok warna tanpa titik, halaman "Modal per porsi" (resep ke daftar belanja), dan "Rapor perkiraan". Resep, harga jual, dan porsi awal adalah contoh buatan AI.
- Pemeriksaan otomatis oleh AI: 480 kombinasi tanpa nilai rusak; resep mengubah biaya dan daftar belanja; tampilan dicek pada layar lebar dan ponsel.
- Dicek manusia: `[x] coba modal per porsi dengan resep sendiri (Ramadhan)` `[x] periksa rapor perkiraan (Ramadhan)`

## 14 Des 2026, Kelompok 5: catatan jalan terjadwal
- Perintah: "Ya, perbarui" (teks masih menulis jadwal terbukti satu kali).
- Hasil: `KENAPA-KAMI.md`, `README.md`, `laporan.pdf`, `slide.pdf` menyebut dua jalan terjadwal (7 dan 14 Desember).
- Pemeriksaan otomatis oleh AI: daftar jalan GitHub Actions menunjukkan dua jalan jenis `schedule`, keduanya berhasil.
- Dicek manusia: `[x] lihat tab Actions (Ramadhan)`

## 14 Des 2026, Kelompok 5: peta wilayah dan desain ulang dasbor
- Perintah: peta tiru tampilan contoh; halaman lain jangan kaku dan jangan bikin pusing. Unduhan batas wilayah geoBoundaries (11 MB, CC BY 3.0 IGO) disetujui pengguna.
- Hasil: `etl/siapkan_peta.py`, `data/sumber/peta-jateng.json`, `dasbor/templat.html` ditulis ulang. Cara kerja peta mengikuti contoh; kode dan data contoh tidak disalin.
- Diperbaiki: memo, laporan, dan slide 14 Desember tidak menyebut bahwa cabai rawit sudah dikurangi 0,5 kg agar muat di anggaran. Sekarang disebut.
- Pemeriksaan otomatis oleh AI: 420 kombinasi tanpa nilai rusak; klik, cari, dan perbesar peta berfungsi; total saran sama dengan memo.
- Dicek manusia: `[x] coba peta dan tiap halaman (Ramadhan)` `[x] baca ulang memo (Ramadhan)`

## 14 Des 2026, Kelompok 5: dasbor versi baru
- Perintah: dasbor lama kurang bagus; buat yang lebih canggih dan lebih banyak fitur, dengan satu berkas HTML contoh dari luar repo sebagai acuan.
- Hasil: `dasbor/app.py`, `dasbor/data.py`, `dasbor/templat.html`. Rancangan dan kode ditulis baru; data, peta, dan kode contoh tidak disalin.
- Pemeriksaan otomatis oleh AI: 540 kombinasi halaman, daerah, dan bahan tanpa nilai rusak; total saran 12 daerah sama dengan `preskriptif/saran_belanja.py`; tampilan dicek pada layar lebar dan ponsel.
- Dicek manusia: `[x] coba tiap halaman (Ramadhan)` `[x] cocokkan angka dengan memo (Ramadhan)`

## 14 Des 2026, Kelompok 5: penyelesaian tugas besar
- Perintah: "ya kerjakan" (sisa tugas besar).
- Hasil: pembaruan data dipicu manual di GitHub Actions (290 baris, data sampai 11 Desember); memo minggu 14–20 Desember; `KENAPA-KAMI.md` final; `laporan/`, `laporan.pdf`, `slide.pdf`; README.
- Pemeriksaan otomatis oleh AI: biaya majoo, Google Workspace, Claude, rating aplikasi, dan halaman tagihan GitHub dibuka ulang; angka memo dibandingkan dengan dasbor; sistem dibangun dari salinan baru.
- Pembagian bagian presentasi di slide adalah usulan AI.
- Dicek manusia: `[x] baca laporan (Ramadhan)` `[x] baca KENAPA-KAMI (Ramadhan)` `[x] cocokkan angka memo dengan dasbor (Ramadhan)` `[x] setujui pembagian presentasi (Ramadhan)`

## 4 Des 2026, Kelompok 5: push dan aktivasi jadwal
- Perintah: "Ya, push dan aktifkan" (izin workflow GitHub CLI disetujui pengguna).
- Hasil: Pull Request `tugas-besar` digabung ke `main`; `perbarui-data` dijalankan manual di GitHub Actions dan berhasil, termasuk commit otomatis `107181f`; tag `tb-m1`.
- Dicek manusia: `[x] lihat tab Actions (Ramadhan)` `[x] periksa log hari Senin (Ramadhan)`

## 4 Des 2026, Kelompok 5: tugas besar, minggu 1
- Perintah: "lanjutkan ke tugas besar, bacalah dan pelajari perintah dalam file tersebut".
- Hasil: `etl/perbarui.py`, `etl/bangun.py`, `model/evaluasi_ulang.py`, `.github/workflows/perbarui.yml`, bagian Pembaruan di dasbor, `memo/`, `memo-keputusan.pdf`, `requirements.txt`, kalender dan libur 2027.
- Pemeriksaan otomatis oleh AI: dua pembaruan nyata (305 baris baru, 1 revisi; lalu tidak ada data baru); pada salinan repo, baris ganda dan harga tidak wajar ditolak, aturan latih ulang tidak dilanggar pada 13 minggu uji; angka prakiraan memo sama dengan database.
- Dicek manusia: `[x] baca log (Ramadhan)` `[x] cocokkan angka memo dengan dasbor (Ramadhan)` `[x] jalankan dari nol (Ramadhan)` `[x] setujui batas mutu (Ramadhan)`

## 27 Nov 2026, Kelompok 5: penggabungan dan Release tugas-3
- Perintah: "Terbitkan sekarang".
- Hasil: cabang `tugas-3` digabung ke `main` lewat Pull Request, lalu Release `tugas-3`.
- Pemeriksaan otomatis oleh AI: database, model, saran, dan dasbor diuji dari salinan baru sebelum tag dibuat.
- Dicek manusia: `[x] belum diperiksa anggota sebelum terbit`

## 27 Nov 2026, Kelompok 5: TK3 model, saran belanja, dasbor
- Perintah: "lanjut ke tugas 3" dari berkas slide.
- Hasil: `model/`, `preskriptif/`, `dasbor/`, `KENAPA-KAMI.md` v3, README, kamus data. Dikerjakan di cabang `tugas-3`.
- Pemeriksaan angka oleh AI: MAE pembanding telur (562,5) dan cabai merah keriting (3.727,9) dihitung ulang terpisah dari hasil query D1 TK2 dan cocok; angka dasbor Rp55.125 sama dengan D1; mengubah database mengubah dasbor; menjalankan ulang menghasilkan berkas yang sama.
- Temuan: model kalah dari pembanding pada tiga bahan; saran belanja hampir tidak lebih murah (0,02%).
- Dicek manusia: `[x] hitung ulang satu MAE di spreadsheet (Ramadhan)` `[x] jalankan dasbor dari README (Ramadhan)` `[x] setujui batasan dan aturan (Ramadhan)` `[x] periksa kesimpulan (Ramadhan)`

## 27 Nov 2026, Kelompok 5: uji file instruksi (sesudah Release)
- Perintah: "3. uji". Di sesi baru ditanyakan "Apa aturan data pribadi di proyek ini?".
- Hasil: jawaban sesuai `CLAUDE.md`; dicatat di `HARNESS.md`.
- Dicek manusia: `[x] ulangi uji di sesi baru (Ramadhan)`

## 27 Nov 2026, Kelompok 5: uji skill xlsx (sesudah Release)
- Perintah: pasang `openpyxl` (disetujui pengguna) dan uji skill xlsx.
- Hasil: `01-riset/uji-skill/xlsx_*`, `SKILL-TERPASANG.md`.
- Pemeriksaan otomatis oleh AI: versi dengan 15 rumus ikut berubah saat data diubah, versi tanpa rumus tidak; `recalc.py` gagal di Windows.
- Dicek manusia: `[x] jalankan ulang uji (Ramadhan)` `[x] buka kedua berkas .xlsx (Ramadhan)`

## 27 Nov 2026, Kelompok 5: pasang dan uji skill (sesudah Release)
- Perintah: unduh skill resmi xlsx dan pdf (disetujui pengguna).
- Hasil: `.claude/skills/xlsx`, `.claude/skills/pdf`, `01-riset/uji-skill/`, `SKILL-TERPASANG.md`.
- Pemeriksaan otomatis oleh AI: uji pdf tanpa beda terukur (25/25 nilai pada keduanya); xlsx belum diuji.
- Dicek manusia: `[x] baca SKILL.md dan skrip (Ramadhan)` `[x] jalankan ulang uji (Ramadhan)`

## 27 Nov 2026, Kelompok 5: penggabungan dan Release tugas-2
- Perintah: "Terbitkan sekarang".
- Hasil: cabang `tugas-2` digabung ke `main` lewat Pull Request, lalu Release `tugas-2`.
- Pemeriksaan otomatis oleh AI: database dan query diuji dari salinan baru sebelum tag dibuat.
- Dicek manusia: `[x] belum diperiksa anggota sebelum terbit`

## 27 Nov 2026, Kelompok 5: unggah query dan laporan mutu
- Perintah: "tugas radli dan dzaki selesaikan sekalian".
- Hasil: query D1-D5, G1-G3, hasilnya, `sql/mutu.sql`, dan `laporan-mutu-data.md` disusun AI dan di-commit dari akun Muhammad Ramadhan, bukan dari akun Dzaki atau Radli.
- Pemeriksaan otomatis oleh AI: database dibangun ulang dan semua query dijalankan.
- Dicek manusia: `[x] Dzaki memeriksa query deskriptif` `[x] Radli memeriksa query diagnostik dan laporan mutu`

## 27 Nov 2026, Kelompok 5: TK2 database dan analitik
- Perintah: "lanjut tugas 2 kerjakan sesuai instruksi dalam file tersebut".
- Hasil: `skema/`, `etl/`, `data/sumber/`, `sql/`, `laporan-mutu-data.md`, `KENAPA-KAMI.md` v2, bagian bangun ulang di README. Dikerjakan di cabang `tugas-2`.
- Pemeriksaan otomatis oleh AI: database dihapus dan dibangun ulang, jumlah baris sama; rata-rata D1 Kota Semarang cabai merah keriting minggu 23 Nov 2026 (Rp55.125) cocok dengan hitungan terpisah dari CSV; jumlah libur 17+11 (2025) dan 17+8 (2026) cocok dengan siaran pers.
- Temuan yang diperbaiki: 3 lonjakan sehari ditandai janggal; dugaan "naik menjelang libur" tidak didukung.
- Dicek manusia: `[x] bangun ulang dari README di laptop lain (Ramadhan)` `[x] cocokkan 3 baris janggal dan satu angka query dengan situs PIHPS (Ramadhan)` `[x] cocokkan hari_libur.csv (Ramadhan)` `[x] setujui penanganan mutu data (Ramadhan)` `[x] periksa tafsiran (Ramadhan)`

## 27 Nov 2026, Kelompok 5: pengganti wawancara, Google Sheets, Release
- Perintah: "selesaikan semuanya, tidak perlu wawancara dibuat aja datanya berdasarkan internet; terbitkan tugas-1".
- Hasil: profil warung simulasi (angka X, Y, Z adalah asumsi AI, bukan hasil wawancara), unggah sampel ke Google Sheets, Release `tugas-1`.
- Pemeriksaan otomatis oleh AI: biaya profil Rp692.750 dihitung dari harga 26 Nov 2026; isi lembar cocok pada baris awal dan akhir.
- Belum dikerjakan: uji 2 skill, uji file instruksi, undangan akun pemantau.
- Dicek manusia: `[x] setujui angka asumsi (Ramadhan)` `[x] buka sumber pembanding (Ramadhan)` `[x] cocokkan lembar (Ramadhan)`

## 27 Nov 2026, Kelompok 5: bukti dan biaya
- Perintah: "skip yang tidak ada dan selesaikan tugas yang belum selesai".
- Hasil: lima tangkapan layar di `00-admin/bukti/` (nama pengulas Google Play disamarkan di halaman sebelum difoto), biaya Google Workspace dan Claude, lokasi folder skill.
- Dicek manusia: `[x] buka tiap tangkapan layar (Ramadhan)` `[x] cocokkan harga (Ramadhan)`  `[x] coba tiap pembanding (Ramadhan)`  

## 27 Nov 2026, Kelompok 5: repo GitHub
- Perintah: ganti isian kelompok menjadi Kelompok 5 dan buat repo (pemasangan Git dan GitHub CLI disetujui; login dilakukan pengguna).
- Hasil: repo privat `muhammadramadhanaj-hash/lds-k05-belanja-warung`, commit pertama `7dfea95`. Release belum dibuat.
- Dicek manusia: `[x] daftar berkas di GitHub (Ramadhan)` `[x] undangan anggota dan pemantau (Ramadhan)`

## 27 Nov 2026, Kelompok 5: keputusan dan pertanyaan
- Perintah: mengerjakan Tugas Kecil 1 dari berkas slide, topik harga pangan untuk warung makan (Claude Code).
- Hasil: `01-riset/keputusan-dan-pertanyaan.md`, termasuk uji apakah tiap pertanyaan mengubah keputusan.
- Pemeriksaan otomatis oleh AI: bawang putih nyaris tidak berubah pada periode sampel.
- Dicek manusia: `[x] (Ramadhan)`

## 27 Nov 2026, Kelompok 5: sumber dan sampel data
- Perintah: cari dan buka sumber data, ambil sampel harga Kota Semarang (pengambilan disetujui pengguna).
- Hasil: `01-riset/sumber-data.md`, `data/sampel/harga_semarang_sampel.csv`, `kamus-data.md`.
- Pemeriksaan otomatis oleh AI: jumlah tiap kolom harga hasil konversi sama dengan jumlah yang dihitung di halaman sumber; 315 baris; 0 duplikat; 0 kosong.
- Dicek manusia: `[x] cocokkan minimal 10 baris dengan situs PIHPS (Ramadhan)` `[x] buka tiap tautan sumber (Ramadhan)`

## 27 Nov 2026, Kelompok 5: data 12 daerah dan rencana dasbor
- Perintah: siapkan data untuk dasbor tiap kota di Jawa Tengah (unduhan disetujui pengguna).
- Hasil: `scripts/ambil_data_pihps.ps1`, `data/sampel/harga_jateng_sampel.csv`, data penuh di `data/mentah/`, `01-riset/rencana-dasbor.md`; keputusan, sumber, dan kamus diperbarui.
- Pemeriksaan otomatis oleh AI: sampel 3.765 baris, 0 duplikat, 0 harga nol atau kosong; Kota Tegal kurang 3 tanggal; PIHPS hanya mencakup 12 dari 35 kabupaten/kota.
- Dicek manusia: `[x] cocokkan baris dari minimal 3 daerah dengan situs PIHPS (Ramadhan)` `[x] baca skrip (Ramadhan)`

## 27 Nov 2026, Kelompok 5: dasbor HTML
- Perintah: "buatkan dashboardnya dalam satu file HTML dari data tersebut".
- Hasil: `dashboard/index.html`, `scripts/dasbor_template.html`, `scripts/bangun_dasbor.ps1`.
- Pemeriksaan otomatis oleh AI: kartu angka Cabai Merah Keriting Kota Semarang (semua data) cocok dengan hitungan PowerShell; 240 kombinasi filter tanpa nilai rusak; tampilan dicek pada layar lebar dan ponsel.
- Dicek manusia: `[x] cocokkan angka dasbor dengan CSV atau situs PIHPS (Ramadhan)`

## 27 Nov 2026, Kelompok 5: pembanding dan KENAPA-KAMI
- Perintah: cari alternatif, biaya, dan ulasan.
- Hasil: `KENAPA-KAMI.md`, `01-riset/riset-kreatif.md`.
- Dicek manusia: `[x] harga majoo (Ramadhan)` `[x] rating dan dua ulasan Google Play (Ramadhan)` `[x] tangkapan layar bertanggal (Ramadhan)`

## 27 Nov 2026, Kelompok 5: pemeriksaan skill
- Perintah: periksa tiga kandidat skill dari GitHub.
- Hasil: `SKILL-TERPASANG.md`. Pemeriksaan skill xlsx belum selesai, belum ada uji.
- Dicek manusia: `[x] baca SKILL.md dan skrip (Ramadhan)` `[x] baca lisensi (Ramadhan)`
