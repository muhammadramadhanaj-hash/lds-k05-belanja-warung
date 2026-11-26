# Query dan Tafsiran

Periode: 1 Januari 2025 sampai 26 November 2026. Harga dalam rupiah per kg. Semua query memakai data tanpa baris janggal. Bangun database lalu jalankan:

```powershell
python etl/muat.py
python etl/jalankan_query.py
```

Tafsiran di bawah adalah draf AI dan perlu diperiksa anggota.

## Deskriptif

| Query | Hasil | Tafsiran |
|---|---|---|
| [D1 harga mingguan](deskriptif/D1-harga-mingguan.sql) | [CSV](hasil/D1-harga-mingguan.csv), 6.000 baris | Contoh: minggu 23 November 2026 di Kota Semarang, cabai merah keriting rata-rata Rp55.125 (Rp54.750 sampai Rp55.750, 4 hari). |
| [D2 harga bulanan](deskriptif/D2-harga-bulanan.sql) | [CSV](hasil/D2-harga-bulanan.csv) | Cabai rawit merah berkisar dari Rp30.484 (Agustus 2025) sampai Rp88.675 (Maret 2026), hampir tiga kali lipat. Telur terendah pada November 2026, Rp23.890. |
| [D3 ringkasan bahan](deskriptif/D3-ringkasan-bahan.sql) | [CSV](hasil/D3-ringkasan-bahan.csv) | Perubahan mingguan rata-rata terbesar ada pada cabai rawit merah (12,31%) dan cabai merah keriting (10,07%), jauh di atas telur (2,26%) dan bawang putih (1,58%). Keputusan waktu beli paling relevan untuk cabai. |
| [D4 peringkat daerah](deskriptif/D4-peringkat-daerah.sql) | [CSV](hasil/D4-peringkat-daerah.csv) | Banyumas termahal untuk cabai merah keriting (Rp52.396, 18,58% di atas rata-rata daerah) dan Sragen termurah (Rp39.230, 11,22% di bawah). Kota Tegal termahal untuk cabai rawit merah dan telur. |
| [D5 kenaikan terbesar](deskriptif/D5-kenaikan-terbesar.sql) | [CSV](hasil/D5-kenaikan-terbesar.csv) | Kenaikan mingguan terbesar 66,4% (cabai merah keriting, Cilacap, minggu 16 Maret 2026). Sepuluh kenaikan terbesar semuanya cabai (9 cabai rawit merah, 1 cabai merah keriting); 7 di antaranya pada minggu 17 November dan 1 Desember 2025. |

## Diagnostik

### [G1 menjelang libur](diagnostik/G1-menjelang-libur.sql) ([CSV](hasil/G1-menjelang-libur.csv))
Dugaan: kenaikan di atas 10% lebih sering menjelang libur. Kelompok libur 45 minggu, minggu lain 54 minggu.

| Bahan | Menjelang atau saat libur | Minggu lain | Tanpa tanggal libur (kelompok libur) |
|---|---:|---:|---:|
| Cabai rawit merah | 13,33% | 30,40% | 15,89% |
| Cabai merah keriting | 19,07% | 21,45% | 19,77% |
| Bawang merah | 6,30% | 9,10% | 6,01% |
| Bawang putih | 2,41% | 0,00% | 2,52% |
| Telur | 0,56% | 0,62% | 0,58% |

**Tafsiran:** dugaan tidak didukung untuk cabai dan bawang merah; pada cabai rawit kenaikan besar justru lebih jarang di sekitar libur. Penjelasan lain: libur menumpuk di bulan tertentu sehingga perbandingan tercampur pola musim. Label "libur" mencakup semua jenis libur, bukan hanya hari raya besar.

### [G2 naik serentak](diagnostik/G2-naik-serentak.sql) ([CSV](hasil/G2-naik-serentak.csv))
Persentase daerah lain yang naik di atas 10% pada minggu yang sama.

| Bahan | Saat daerah acuan naik | Saat tidak naik |
|---|---:|---:|
| Cabai rawit merah | 74,89% | 7,35% |
| Cabai merah keriting | 64,46% | 9,09% |
| Bawang merah | 40,86% | 5,02% |
| Bawang putih | 40,56% | 0,66% |
| Telur | 10,39% | 0,53% |

**Tafsiran:** lonjakan cabai cenderung terjadi bersamaan di banyak daerah, sehingga penyebabnya kemungkinan lebih luas daripada kondisi satu pasar. Ini tidak membuktikan sebab; pasokan bersama, cuaca, atau distribusi belum diuji. Pasangan daerah dihitung berulang dan tidak saling bebas.

### [G3 sebelum Idul Fitri](diagnostik/G3-sebelum-idul-fitri.sql) ([CSV](hasil/G3-sebelum-idul-fitri.csv))
Rata-rata 14 hari sebelum Idul Fitri dibanding 14 hari sebelum masa itu.

| Bahan | 2025 | 2026 |
|---|---:|---:|
| Cabai merah keriting | +4,04% | +17,18% |
| Cabai rawit merah | +4,04% | +9,37% |
| Bawang merah | +8,66% | -2,53% |
| Bawang putih | +0,87% | -0,53% |
| Telur | -6,50% | -1,13% |

**Tafsiran:** hanya cabai yang naik pada kedua tahun, dengan besar yang jauh berbeda. Telur justru turun. Baru ada dua Idul Fitri, jadi belum bisa disebut pola.

## Dugaan yang belum diuji
Musim hujan dan pasokan dari daerah produsen. Kami belum punya data riwayatnya.
