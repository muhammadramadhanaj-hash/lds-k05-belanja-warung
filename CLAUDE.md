# CLAUDE.md

## Tujuan proyek
Sistem database dan dasbor harga bahan pangan untuk 12 kabupaten/kota Jawa Tengah yang tersedia di PIHPS, untuk membantu pemilik warung makan menentukan jumlah cabai rawit merah, cabai merah keriting, bawang merah, bawang putih, dan telur ayam yang dibeli tiap minggu.

## Aturan AI dan data
- Jangan menulis kunci, token, atau sandi ke berkas apa pun. Simpan di `.env`.
- Data pribadi (nama, nomor HP, email, alamat, NIK orang sungguhan) tidak masuk repo. Buang kolomnya sebelum data disimpan.
- Data mitra tidak ditempel ke layanan AI yang memakai percakapan untuk melatih model.
- Jangan mengubah isi `data/mentah/`.
- Sumber data atau tautan yang belum dibuka sendiri tidak boleh masuk tabel.
- Setiap harga dan angka ditulis bersama sumber dan tanggal cek.
- Kutipan ulasan dicocokkan dengan tangkapan layarnya. Dilarang scraping massal.
- Dilarang force push. Tag rilis tidak dipindah atau dihapus.

## Struktur folder
- `00-admin/` anggota dan bukti
- `01-riset/` riset
- `data/sampel/` sampel data
- `data/mentah/` berkas asli (tidak di-commit)
- `kamus-data.md` kamus data
- `scripts/` skrip pengambilan data dan pemasang nyala otomatis
- `data/sumber/` CSV siap muat
- `skema/`, `etl/`, `sql/` database dan query
- `model/`, `preskriptif/` prediksi dan saran belanja
- `dasbor/` dasbor yang membaca database (`dashboard/` adalah versi awal)
- `memo/`, `laporan/` penyusun memo, laporan, dan slide
- `log/` log pembaruan data

## Kebiasaan mengisi Log AI
Setiap pekerjaan AI yang hasilnya masuk repo dicatat di `LOG-AI.md`: tanggal, nama anggota, perintah, hasil, dan yang dicek manusia. AI tidak boleh mengisi bagian "Dicek" atas nama manusia.
