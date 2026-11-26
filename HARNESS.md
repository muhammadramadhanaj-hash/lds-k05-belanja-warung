# HARNESS

| Hal | Isi |
|---|---|
| Harness | Claude Code, dipasang di laptop `[nama anggota]` |
| Biaya | `[cek sendiri paket yang dipakai, tulis harga, tautan, tanggal]` |
| Agent Skills | Folder `.claude/skills/` (cocokkan dengan dokumentasi resmi, tulis tautannya) |
| File instruksi | `DRAFT AWAL.md` (nama ini tidak dibaca otomatis oleh Claude Code) |
| Bukti GitHub | [commit 7dfea95](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/commit/7dfea95), pesannya memuat baris Co-authored-by |
| Aplikasi lain | Google Sheets, lihat di bawah |

## Uji file instruksi
Buka sesi baru di folder repo, tanyakan: "Apa aturan data pribadi di proyek ini?"
Hasil: `[tulis jawaban AI dan apakah sesuai DRAFT AWAL.md]`

## Sambungan ke aplikasi lain

| Hal | Isi |
|---|---|
| Aplikasi | Google Sheets `[nama lembar]` |
| Cara | `[konektor/MCP sesuai dokumentasi, atau ekspor CSV ke data/sampel/]` |
| Uji | AI membaca lembar berisi sampel: `[jumlah baris]` baris, `[jumlah]` kolom (untuk `harga_jateng_sampel.csv` seharusnya 3.765 baris data, 7 kolom) |
| Dicek | `[nama]` membuka lembar dan mencocokkan |
| Bukti | `00-admin/bukti/sambungan-sheets.png` |
