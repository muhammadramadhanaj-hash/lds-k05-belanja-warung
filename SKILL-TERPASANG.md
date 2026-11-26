# Skill Terpasang

Diperiksa dengan bantuan AI, 27 November 2026. Dua skill dipasang di `.claude/skills/` setelah Release `tugas-1` dan `tugas-2` terbit, sehingga tidak ada di kedua tag itu.

| Skill | Sumber dan commit | Lisensi | Periksa keamanan | Hasil uji | Keputusan |
|---|---|---|---|---|---|
| pdf | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/pdf), `e4bb5d9` (16 Nov 2026) | `LICENSE.txt` di folder skill, Apache 2.0 (bagian awal dan akhir dibaca) | `SKILL.md` dibaca; 8 skrip dicari dengan pola akses jaringan, kunci, dan penghapusan: tidak ada temuan | Tanpa dan dengan panduan: keduanya 1 halaman, 25/25 nilai terbaca, tidak ada baris melewati tepi. Bedanya hanya tampilan (tabel berjudul). **Tidak ada beda terukur** | Dipasang, di-commit. Manfaat belum terbukti |
| xlsx | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/xlsx), `e4bb5d9` | `LICENSE.txt` di folder skill, Apache 2.0 (berkas identik dengan milik pdf) | `SKILL.md` dibaca; 12 skrip dicari dengan pola yang sama. Tidak terlihat akses internet atau pembacaan kunci. `soffice.py` menjalankan LibreOffice, dan pada lingkungan tertentu mengompilasi pustaka C dengan `gcc` lalu memuatnya lewat `LD_PRELOAD`. Penghapusan hanya terlihat pada berkas sementara buatannya | Tanpa panduan: 0 rumus; satu harga diubah menjadi 999.999, ringkasan tetap 26.900. Dengan panduan: 15 rumus; ringkasan ikut menjadi 999.999. Nilai awal keduanya sama. `recalc.py` bawaan skill **gagal di Windows** (`socket` tidak punya `AF_UNIX`), jadi rumus dihitung lewat LibreOffice langsung | Dipasang, di-commit. Dipakai untuk rumus; `recalc.py` tidak bisa dipakai di Windows ini |
| data-detective | [dewdew978/data-detective-skill](https://github.com/dewdew978/data-detective-skill), `c268e1f` (7 Nov 2026), 0 bintang | MIT di akar repo; tidak ada LICENSE di folder skill | 4 berkas folder skill dibaca. Tidak terlihat akses internet, pembacaan kunci, atau penghapusan berkas | Tidak diuji | **Ditolak**: lisensi tidak ada di folder skill, pembuat belum dikenal (0 bintang) |
| csv-pii-scanner | [sisodiabhumca/agent-skills](https://github.com/sisodiabhumca/agent-skills), `4f87d06` (26 Nov 2026), 1 bintang | MIT di akar repo; tidak ada LICENSE di folder skill | `SKILL.md`, README, dan skrip dibaca. Tidak terlihat akses internet atau penghapusan berkas | Tidak diuji | **Ditolak**: kata kunci nama kolom hanya bahasa Inggris, sehingga `nama`, `alamat`, `nik`, `no_hp` tidak dikenali dari judul kolom |

Pemeriksaan skrip xlsx dan pdf berupa pencarian pola, bukan pembacaan seluruh baris.

## Cara uji skill pdf
Tugas: membuat PDF ringkasan hasil query D3. Skrip dan hasil ada di [01-riset/uji-skill/](01-riset/uji-skill/).

```powershell
python 01-riset/uji-skill/tanpa_skill.py
python 01-riset/uji-skill/dengan_skill.py
python 01-riset/uji-skill/bandingkan.py
```

Batas uji: kedua skrip ditulis AI yang sama dalam satu sesi setelah membaca `SKILL.md`, jadi bukan perbandingan buta. Skill tidak dimuat lewat sesi harness baru.

## Cara uji skill xlsx
Tugas: ringkasan rata-rata, terendah, dan tertinggi harga Kota Semarang per bahan dalam berkas .xlsx. Perlu `openpyxl` (diuji dengan 3.1.5), `pandas`, dan LibreOffice. Folder `program` LibreOffice ditaruh di akhir PATH supaya Python bawaannya tidak menggantikan Python sistem.

```powershell
$env:Path = $env:Path + ';C:\Program Files\LibreOffice\program'
python 01-riset/uji-skill/xlsx_tanpa_skill.py
python 01-riset/uji-skill/xlsx_dengan_skill.py
python 01-riset/uji-skill/xlsx_bandingkan.py
```

Batas uji sama dengan uji pdf: bukan perbandingan buta. Perbedaan berasal dari aturan "pakai rumus" di `SKILL.md`.

## Prompt pemeriksaan
> Baca seluruh isi folder skill ini, termasuk skripnya. Daftar setiap perintah yang mengakses internet, membaca kunci atau token, atau menghapus berkas. Kutip baris aslinya.
