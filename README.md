# lds-k05-belanja-warung

Sistem database kelompok untuk membantu pemilik warung makan di Jawa Tengah menentukan belanja bahan pangan mingguan. Rencana lanjutan: dasbor untuk 12 kabupaten/kota yang tersedia di PIHPS.

## Papan Status

Tautan memakai versi tag tiap tugas. Uji tiap tautan setelah Release terbit.

| Tugas | Berkas | Penanggung jawab | Status |
|---|---|---|---|
| TK1 | [01-riset/keputusan-dan-pertanyaan.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/01-riset/keputusan-dan-pertanyaan.md) | Kelompok 5 | Draf; memakai profil simulasi, tanpa wawancara |
| TK1 | [01-riset/sumber-data.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/01-riset/sumber-data.md) | Kelompok 5 | Draf |
| TK1 | [01-riset/riset-kreatif.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/01-riset/riset-kreatif.md) | Kelompok 5 | Draf, tangkapan layar ada; belum dicoba anggota |
| TK1 | [data/sampel/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-1/data/sampel), [kamus-data.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/kamus-data.md) | Kelompok 5 | Perlu dicocokkan anggota |
| TK1 | [01-riset/rencana-dasbor.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/01-riset/rencana-dasbor.md), [scripts/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-1/scripts) | Kelompok 5 | Dasbor versi awal di `dashboard/index.html`, belum diperiksa anggota |
| TK1 | [KENAPA-KAMI.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/KENAPA-KAMI.md) v1 | Kelompok 5 | Draf, tangkapan layar ulasan ada; perlu diperiksa anggota |
| TK1 | [HARNESS.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/HARNESS.md), [SKILL-TERPASANG.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/SKILL-TERPASANG.md) | Semua | Google Sheets dan bukti commit ada; uji skill dan uji file instruksi belum |
| TK1 | [LOG-AI.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-1/LOG-AI.md) | Semua | Kolom pemeriksaan manusia belum diisi |
| TK2 | [skema/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-2/skema) | Kelompok 5 | Draf |
| TK2 | [etl/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-2/etl), [data/sumber/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-2/data/sumber) | Kelompok 5 | Diuji AI, perlu diuji anggota |
| TK2 | [sql/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-2/sql): 5 deskriptif, 3 diagnostik, hasil, tafsiran | Kelompok 5 | Draf, tafsiran perlu diperiksa |
| TK2 | [laporan-mutu-data.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-2/laporan-mutu-data.md) | Kelompok 5 | Penanganan perlu disetujui kelompok |
| TK2 | [KENAPA-KAMI.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-2/KENAPA-KAMI.md) v2, [LOG-AI.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-2/LOG-AI.md) | Semua | Kolom pemeriksaan manusia belum diisi |

| TK3 | [model/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-3/model), [hasil evaluasi](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-3/model/hasil-evaluasi.md) | Kelompok 5 | Draf; satu angka MAE perlu dicek anggota |
| TK3 | [preskriptif/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-3/preskriptif) | Kelompok 5 | Draf; batasan masih asumsi simulasi |
| TK3 | [dasbor/](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/tree/tugas-3/dasbor) | Kelompok 5 | Versi pertama, dijalankan lokal |
| TK3 | [KENAPA-KAMI.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-3/KENAPA-KAMI.md) v3, [LOG-AI.md](https://github.com/muhammadramadhanaj-hash/lds-k05-belanja-warung/blob/tugas-3/LOG-AI.md) | Semua | Kolom pemeriksaan manusia belum diisi |

## Menjalankan dasbor
Perlu Python 3 dan `numpy`. Dari folder repo:

```powershell
pip install numpy
```

```powershell
python etl/muat.py
```

```powershell
python model/latih.py
```

```powershell
python preskriptif/saran_belanja.py
```

```powershell
python dasbor/app.py
```

Buka http://127.0.0.1:8501. Tekan Ctrl+C untuk berhenti. Dasbor membaca `harga.sqlite` setiap halaman dimuat dan hanya bisa dibuka dari komputer yang menjalankannya.

## Membangun database dari nol
Perlu Python 3 (diuji dengan 3.12). Tidak ada paket tambahan. Dari folder repo:

```powershell
python etl/muat.py
```

Hasil yang benar:

```
daerah 12
komoditas 5
kalender 730
hari_libur 53
harga_mentah 29675
harga 29675
```

Lalu jalankan pemeriksaan mutu dan 8 query (hasil ditulis ke `sql/hasil/`):

```powershell
python etl/jalankan_query.py
```

Memperbarui data (hanya bila perlu; angka di atas dan semua tafsiran ikut berubah): jalankan `scripts/ambil_data_pihps.ps1`, lalu `python etl/siapkan_sumber.py`.

## Isi repo

| Lokasi | Isi |
|---|---|
| `00-admin/` | Anggota dan bukti |
| `01-riset/` | Keputusan, sumber data, riset pembanding |
| `data/sampel/` | Sampel data yang boleh masuk repo |
| `data/mentah/` | Berkas asli, tidak di-commit |
| `data/sumber/` | CSV siap muat ke database |
| `kamus-data.md` | Penjelasan kolom data dan tabel |
| `skema/`, `etl/`, `sql/` | Skema, pembangunan database, query dan hasil |
| `laporan-mutu-data.md` | Hasil pemeriksaan mutu data |
| `scripts/` | Skrip pengambilan data PIHPS dan pembuat dasbor |
| `model/` | Skrip prediksi dan hasil evaluasi |
| `preskriptif/` | Saran belanja |
| `dasbor/` | Dasbor TK3 yang membaca database |
| `dashboard/` | Dasbor awal satu berkas HTML (data tertanam) |
| `CLAUDE.md` | Instruksi untuk AI |
