# Inventaris Sumber Data

Halaman sumber 1 sampai 3 dibuka dengan bantuan AI pada 27 November 2026. Anggota tetap wajib membuka tiap tautan sendiri.

| No | Sumber | Cara mengambil | Lisensi atau izin | Frekuensi | Perkiraan baris | Data pribadi |
|---|---|---|---|---|---|---|
| 1 | [PIHPS Nasional, Bank Indonesia](https://www.bi.go.id/hargapangan/TabelHarga/PasarTradisionalDaerah): harga pasar tradisional, 12 kabupaten/kota Jawa Tengah | `scripts/ambil_data_pihps.ps1` (memanggil layanan data yang dipakai halaman tabel); manual: tombol Download | Lisensi pemakaian ulang **tidak ditemukan**. Cantumkan sumber; tanyakan izin ke bicara@bi.go.id | Hari kerja | 29.675 (1 Jan 2025 sampai 26 Nov 2026, 5 komoditas, 12 daerah) | Tidak ada |
| 2 | [Hari libur nasional dan cuti bersama 2027, Kemenko PMK](https://www.kemenkopmk.go.id/index.php/node/6444) (SKB Nomor 1205, 3, dan 2 Tahun 2026) | Diketik dari siaran pers | Pengumuman resmi pemerintah; syarat pakai situs belum diperiksa | Tahunan | 26 untuk 2027 (18 libur, 8 cuti bersama) | Tidak ada |
| 3 | [Prakiraan cuaca terbuka BMKG](https://data.bmkg.go.id/prakiraan-cuaca/) | API JSON per kode kelurahan, batas 60 permintaan per menit per IP | Wajib mencantumkan BMKG sebagai sumber | 2 kali sehari | Hanya 3 hari ke depan, per 3 jam | Tidak ada |
| 4 | Catatan belanja dan pemakaian bahan dari warung mitra | Formulir atau Google Sheets | **Tidak ada.** Diganti profil simulasi di [keputusan-dan-pertanyaan.md](keputusan-dan-pertanyaan.md); data nyata kelak perlu izin tertulis pemilik | Mingguan | Belum ada | Jangan catat nama atau nomor HP |

## Catatan
- Sumber utama: nomor 1. Volumenya melewati 500 baris dan mencakup lebih dari 24 minggu.
- PIHPS hanya mencakup 12 dari 35 kabupaten/kota. Daftarnya ada di [rencana-dasbor.md](rencana-dasbor.md).
- Berkas penuh disimpan di `data/mentah/` dan tidak di-commit. Anggota lain membuatnya ulang dengan skrip.
- Harga PIHPS disurvei Senin sampai Jumat di dua pasar tradisional utama tiap kota sampel ([FAQ PIHPS](https://www.bi.go.id/hargapangan/Informasi/FAQ)). Harga di warung langganan bisa berbeda.
- Hari libur 2025 dan 2026 sudah diketik ke `data/sumber/hari_libur.csv` pada TK2 (53 baris); tautannya ada di `kamus-data.md`.
- BMKG tidak menyediakan riwayat cuaca pada halaman tersebut, sehingga cuaca tidak dipakai untuk menjelaskan harga masa lalu.
- Tanpa sumber 4, nilai kebutuhan, anggaran, dan daya simpan memakai asumsi simulasi.
