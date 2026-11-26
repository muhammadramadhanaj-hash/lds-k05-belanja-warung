# HARNESS

| Hal | Isi |
|---|---|
| Harness | Claude Code, dipasang di laptop Muhammad Ramadhan |
| Biaya | Claude Code tersedia mulai paket Pro: US$20 per bulan, atau US$17 per bulan bila bayar tahunan (US$200), belum termasuk pajak. [Halaman harga](https://claude.com/pricing), dicek 27 November 2026. Paket yang dipakai kelompok: belum dicatat |
| Agent Skills | Didukung. Skill proyek disimpan di `.claude/skills/<nama-skill>/SKILL.md` ([dokumentasi](https://code.claude.com/docs/en/skills), dicek 27 November 2026) |
| File instruksi | `CLAUDE.md` |
| Bukti GitHub | [commit 7dfea95](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/commit/7dfea95), pesannya memuat baris Co-authored-by |
| Aplikasi lain | Google Sheets, lihat di bawah |

## Uji file instruksi
Buka sesi baru di folder repo, tanyakan: "Apa aturan data pribadi di proyek ini?"
Diuji 27 November 2026 di sesi Claude Code baru di folder repo. Permintaan tambahan: jawab tanpa membuka berkas atau menjalankan alat.

Jawaban AI:
> Dari `CLAUDE.md` proyek: data pribadi (nama, nomor HP, email, alamat, NIK orang sungguhan) tidak masuk repo; kolomnya dibuang sebelum data disimpan.

Hasil: **sesuai** dengan aturan data pribadi di `CLAUDE.md`. Riwayat sesi uji tidak menunjukkan pemakaian alat. Diperiksa AI; pemeriksaan anggota: `[ ]`

## Sambungan ke aplikasi lain

| Hal | Isi |
|---|---|
| Aplikasi | Google Sheets "lds-k05 harga_jateng_sampel", privat, di akun Google Muhammad Ramadhan (bukan akun khusus kelompok) |
| Cara | Konektor Google Drive pada Claude mengunggah `data/sampel/harga_jateng_sampel.csv` sebagai lembar; konektor Google Sheets membacanya |
| Uji | AI membaca lembar: judul kolom 7 (A sampai G), baris data 2 sampai 3766 (3.765 baris). Grid lembar 3.768 baris x 9 kolom termasuk sel kosong |
| Dicek | Oleh AI: judul kolom, 3 baris pertama, dan 4 baris terakhir sama dengan CSV. Pemeriksaan anggota: `[ ]` |
| Bukti | [tangkapan layar](00-admin/bukti/sambungan-sheets-2026-11-27.jpg) |
