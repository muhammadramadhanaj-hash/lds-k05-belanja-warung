# HARNESS

| Hal | Isi |
|---|---|
| Harness | Claude Code, dipasang di laptop `[nama anggota]` |
| Biaya | Claude Code tersedia mulai paket Pro: US$20 per bulan, atau US$17 per bulan bila bayar tahunan (US$200), belum termasuk pajak. [Halaman harga](https://claude.com/pricing), dicek 27 November 2026. Paket yang dipakai kelompok: `[isi]` |
| Agent Skills | Didukung. Skill proyek disimpan di `.claude/skills/<nama-skill>/SKILL.md` ([dokumentasi](https://code.claude.com/docs/en/skills), dicek 27 November 2026) |
| File instruksi | `CLAUDE.md` |
| Bukti GitHub | [commit 7dfea95](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/commit/7dfea95), pesannya memuat baris Co-authored-by |
| Aplikasi lain | Google Sheets, lihat di bawah |

## Uji file instruksi
Buka sesi baru di folder repo, tanyakan: "Apa aturan data pribadi di proyek ini?"
Hasil: `[tulis jawaban AI dan apakah sesuai CLAUDE.md]`

## Sambungan ke aplikasi lain

| Hal | Isi |
|---|---|
| Aplikasi | Google Sheets `[nama lembar]` |
| Cara | `[konektor/MCP sesuai dokumentasi, atau ekspor CSV ke data/sampel/]` |
| Uji | AI membaca lembar berisi sampel: `[jumlah baris]` baris, `[jumlah]` kolom (untuk `harga_jateng_sampel.csv` seharusnya 3.765 baris data, 7 kolom) |
| Dicek | `[nama]` membuka lembar dan mencocokkan |
| Bukti | `00-admin/bukti/sambungan-sheets.png` |
