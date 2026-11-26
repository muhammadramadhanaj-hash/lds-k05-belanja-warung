# Skill Terpasang

Pemeriksaan awal: pembacaan isi berkas di GitHub dengan bantuan AI, 27 November 2026. **Belum ada skill yang dipasang atau diuji.**

| Skill | Sumber dan commit | Lisensi | Periksa keamanan | Hasil uji | Keputusan |
|---|---|---|---|---|---|
| data-detective | [dewdew978/data-detective-skill](https://github.com/dewdew978/data-detective-skill), `c268e1f` (7 Nov 2026), 0 bintang | MIT di akar repo; tidak ada LICENSE di folder skill | 4 berkas folder skill dibaca. Di kedua skrip tidak terlihat akses internet, pembacaan kunci, atau penghapusan berkas. Skrip menulis laporan ke folder keluaran (bisa menimpa laporan lama). Laporan memuat contoh nilai asli | `[belum diuji]` | Usul: pasang di laptop saja, jangan di-commit |
| xlsx | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/xlsx), `e4bb5d9` (16 Nov 2026) | `LICENSE.txt` di folder skill; bagian awalnya Apache 2.0 (baca sampai habis) | **Belum diperiksa**: baru daftar berkas dan awal lisensi. Ada banyak skrip Python yang harus dibaca | `[belum diuji]` | Ditunda sampai diperiksa |
| csv-pii-scanner | [sisodiabhumca/agent-skills](https://github.com/sisodiabhumca/agent-skills), `4f87d06` (26 Nov 2026), 1 bintang | MIT di akar repo; tidak ada LICENSE di folder skill | SKILL.md, README.md, dan skrip dibaca. Tidak terlihat akses internet atau penghapusan berkas | Tidak diuji | **Ditolak**: kata kunci nama kolom hanya bahasa Inggris, sehingga `nama`, `alamat`, `nik`, `no_hp` tidak dikenali dari judul kolom. Pemeriksaan isi hanya mengenali pola email, telepon, IP, SSN, dan kartu, jadi nama dan alamat orang Indonesia bisa lolos |

## Rencana uji (kerjakan dua kali: tanpa dan dengan skill)
Tugas: "Periksa kualitas `data/sampel/harga_jateng_sampel.csv`: jumlah baris, duplikat, nilai kosong, tipe campuran, tanggal yang hilang per daerah, dan ringkasan angka."

Pembanding yang sudah dihitung dengan PowerShell: 3.765 baris, 0 duplikat pada gabungan tanggal, komoditas, dan daerah, 0 harga kosong, Kota Tegal kurang 3 tanggal.

Catatan: data-detective merangkum seluruh kolom harga sekaligus, tidak per komoditas. Perhatikan hal ini saat membandingkan.

## Prompt pemeriksaan
> Baca seluruh isi folder skill ini, termasuk skripnya. Daftar setiap perintah yang mengakses internet, membaca kunci atau token, atau menghapus berkas. Kutip baris aslinya.
