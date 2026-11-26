"""Saran belanja mingguan dari prediksi harga, dengan batasan warung simulasi.

Jalankan setelah model/latih.py:  python preskriptif/saran_belanja.py
"""
import csv
import sqlite3
from datetime import date
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
DB = AKAR / "harga.sqlite"
SINI = AKAR / "preskriptif"

# Batasan: ASUMSI SIMULASI (01-riset/keputusan-dan-pertanyaan.md), bukan hasil wawancara.
# kode: (kebutuhan kg per minggu, lama simpan hari)
BAHAN = {
    "com_16": (3.0, 3),
    "com_14": (2.0, 3),
    "com_11": (3.0, 14),
    "com_12": (1.5, 14),
    "com_10": (10.0, 7),
}
ANGGARAN = 750_000
# Ditetapkan sebelum uji dan tidak disetel pada data uji.
AMBANG_NAIK = 0.02      # beli maksimum di awal bila prediksi naik lebih dari 2%
HARI_MINIMUM = 2        # bila tidak, awal minggu hanya beli untuk 2 hari
LANGKAH_KG = 0.25


def bulat(kg):
    return round(kg / LANGKAH_KG) * LANGKAH_KG


def jumlah_awal(kode, perubahan):
    kebutuhan, simpan = BAHAN[kode]
    hari = min(simpan, 7) if perubahan > AMBANG_NAIK else min(simpan, HARI_MINIMUM)
    return min(kebutuhan, bulat(kebutuhan * hari / 7))


def susun_saran(con):
    hasil = []
    daerah = [r[0] for r in con.execute("SELECT kode_daerah FROM daerah ORDER BY nama")]
    for d in daerah:
        baris = {}
        for kode, p_akhir, pred, minggu in con.execute(
                """SELECT kode_komoditas, harga_terakhir, prediksi, awal_minggu
                   FROM prediksi_depan WHERE kode_daerah = ?""", (d,)):
            perubahan = pred / p_akhir - 1
            awal = jumlah_awal(kode, perubahan)
            baris[kode] = dict(minggu=minggu, daerah=d, kode=kode, awal=awal, tunda=BAHAN[kode][0] - awal,
                               dikurangi=0.0, p_awal=p_akhir, p_tunda=pred, perubahan=perubahan)

        def total():
            return sum(b["awal"] * b["p_awal"] + b["tunda"] * b["p_tunda"] for b in baris.values())

        # Bila melebihi anggaran: kurangi bahan dengan harga per kg tertinggi, bagian tunda lebih dulu.
        for b in sorted(baris.values(), key=lambda b: -b["p_tunda"]):
            while total() > ANGGARAN and b["awal"] + b["tunda"] > 0:
                bagian = "tunda" if b["tunda"] > 0 else "awal"
                potong = min(LANGKAH_KG, b[bagian])
                b[bagian] -= potong
                b["dikurangi"] += potong
        for b in baris.values():
            b["total"] = total()
        hasil.extend(baris.values())
    return hasil


def simulasi(con):
    """Biaya belanja pada 20 minggu uji. Beli awal = harga hari pertama minggu itu;
    beli tunda = rata-rata harga Rabu sampai Jumat. Jumlah total sama di semua strategi."""
    harga = {}
    for minggu, hari, d, k, h in con.execute(
            """SELECT k.awal_minggu, h.tanggal, h.kode_daerah, h.kode_komoditas, h.harga
               FROM harga_analisis h JOIN kalender k USING (tanggal) ORDER BY h.tanggal"""):
        harga.setdefault((minggu, d, k), []).append((hari, h))
    dipakai = dict(con.execute("SELECT kode_komoditas, dipakai FROM pilihan_metode"))
    total = {}
    for minggu, d, k, lalu, model in con.execute(
            "SELECT awal_minggu, kode_daerah, kode_komoditas, harga_minggu_sebelumnya, model FROM prediksi_uji"):
        deret = harga[minggu, d, k]
        p_awal = deret[0][1]
        belakang = [h for t, h in deret if date.fromisoformat(t).weekday() >= 2]
        p_tunda = sum(belakang) / len(belakang) if belakang else sum(h for _, h in deret) / len(deret)
        kebutuhan, simpan = BAHAN[k]
        maksimum = min(kebutuhan, bulat(kebutuhan * min(simpan, 7) / 7))
        strategi = {
            "aturan_dengan_model": jumlah_awal(k, model / lalu - 1),
            "aturan_dengan_metode_terpilih": jumlah_awal(k, model / lalu - 1 if dipakai[k] == "model" else 0.0),
            "selalu_bertahap": jumlah_awal(k, 0.0),
            "selalu_maksimum_di_awal": maksimum,
        }
        for nama, awal in strategi.items():
            total[d, nama] = total.get((d, nama), 0.0) + awal * p_awal + (kebutuhan - awal) * p_tunda
    return total


def rp(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")


def kg(x):
    return f"{x:g}".replace(".", ",")


def main():
    con = sqlite3.connect(DB)
    saran = susun_saran(con)
    sim = simulasi(con)
    con.executescript("""
        DROP TABLE IF EXISTS saran; DROP TABLE IF EXISTS simulasi;
        CREATE TABLE saran (awal_minggu TEXT, kode_daerah INTEGER, kode_komoditas TEXT,
            beli_awal_kg REAL, beli_tunda_kg REAL, dikurangi_kg REAL, harga_awal REAL,
            harga_tunda REAL, perubahan_persen REAL, total_daerah REAL, anggaran REAL,
            PRIMARY KEY (kode_daerah, kode_komoditas));
        CREATE TABLE simulasi (kode_daerah INTEGER, strategi TEXT, total_biaya REAL,
            PRIMARY KEY (kode_daerah, strategi));
    """)
    con.executemany("INSERT INTO saran VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    [(b["minggu"], b["daerah"], b["kode"], b["awal"], b["tunda"], b["dikurangi"], b["p_awal"],
                      b["p_tunda"], 100 * b["perubahan"], b["total"], ANGGARAN) for b in saran])
    con.executemany("INSERT INTO simulasi VALUES (?,?,?)", [(d, s, v) for (d, s), v in sim.items()])
    con.commit()

    with open(SINI / "saran-belanja.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        k = con.execute("""SELECT s.awal_minggu, d.nama AS daerah, k.nama AS komoditas, s.beli_awal_kg, s.beli_tunda_kg,
            s.dikurangi_kg, ROUND(s.harga_awal) AS harga_awal, ROUND(s.harga_tunda) AS harga_tunda,
            ROUND(s.perubahan_persen, 2) AS perubahan_persen, ROUND(s.total_daerah) AS total_daerah, s.anggaran
            FROM saran s JOIN daerah d USING (kode_daerah) JOIN komoditas k USING (kode_komoditas)
            ORDER BY d.nama, k.nama""")
        w.writerow([x[0] for x in k.description])
        w.writerows(k.fetchall())

    semarang = con.execute("SELECT kode_daerah FROM daerah WHERE nama = 'Kota Semarang'").fetchone()[0]
    rows = con.execute("""SELECT k.nama, s.perubahan_persen, s.beli_awal_kg, s.beli_tunda_kg, s.dikurangi_kg,
        s.harga_awal, s.harga_tunda, s.total_daerah, s.awal_minggu FROM saran s JOIN komoditas k USING (kode_komoditas)
        WHERE s.kode_daerah = ? ORDER BY k.nama""", (semarang,)).fetchall()
    teks = ["# Saran Belanja", "", "Dibuat otomatis oleh `preskriptif/saran_belanja.py`. Jangan diubah manual.", "",
            "## Batasan (asumsi simulasi, bukan hasil wawancara)", "",
            "| Bahan | Kebutuhan per minggu | Lama simpan |", "|---|---:|---:|"]
    for kode, (butuh, simpan) in BAHAN.items():
        nama = con.execute("SELECT nama FROM komoditas WHERE kode_komoditas = ?", (kode,)).fetchone()[0]
        teks.append(f"| {nama} | {kg(butuh)} kg | {simpan} hari |")
    teks += ["", f"Anggaran paling banyak {rp(ANGGARAN)} per minggu.", "", "## Aturan",
             f"1. Bila prediksi harga minggu depan naik lebih dari {AMBANG_NAIK:.0%}, beli di awal minggu sebanyak yang tahan disimpan (paling banyak kebutuhan seminggu).",
             f"2. Selain itu, beli di awal hanya untuk {HARI_MINIMUM} hari; sisanya pertengahan minggu.",
             f"3. Jumlah dibulatkan ke kelipatan {kg(LANGKAH_KG)} kg.",
             "4. Bila perkiraan biaya melebihi anggaran, kurangi bahan termahal per kg, bagian pertengahan minggu lebih dulu.", "",
             f"## Saran untuk Kota Semarang, minggu {rows[0][8]}", "",
             "| Bahan | Prediksi perubahan | Beli awal minggu | Beli pertengahan minggu | Dikurangi | Perkiraan biaya |",
             "|---|---:|---:|---:|---:|---:|"]
    for nama, ubah, awal, tunda, kurang, pa, pt, _, _ in rows:
        teks.append(f"| {nama} | {ubah:+.1f}% | {kg(awal)} kg | {kg(tunda)} kg | {kg(kurang)} kg | {rp(awal * pa + tunda * pt)} |")
    total = rows[0][7]
    teks += [f"| **Total** | | | | | **{rp(total)}** (anggaran {rp(ANGGARAN)}) |", "",
             "Saran untuk 12 daerah: [saran-belanja.csv](saran-belanja.csv).", "",
             "## Uji pada masa data uji (6 Juli sampai 16 November 2026, 20 minggu)", "",
             "Biaya awal = harga hari pertama minggu itu; biaya pertengahan = rata-rata Rabu sampai Jumat. Jumlah yang dibeli sama di semua strategi, tanpa pemotongan anggaran. Cara belanja warung yang sebenarnya tidak diketahui; \"selalu bertahap\" dipakai sebagai pembanding.", "",
             "| Strategi | Kota Semarang, 20 minggu | Selisih dari bertahap | Rata-rata 12 daerah | Selisih dari bertahap |",
             "|---|---:|---:|---:|---:|"]
    label = {"selalu_bertahap": "Selalu bertahap", "selalu_maksimum_di_awal": "Selalu maksimum di awal",
             "aturan_dengan_model": "Aturan + model (semua bahan)",
             "aturan_dengan_metode_terpilih": "Aturan + metode terpilih"}
    rata = {s: sum(v for (d, n), v in sim.items() if n == s) / 12 for s in label}
    for s, nama in label.items():
        a = sim[semarang, s]
        teks.append(f"| {nama} | {rp(a)} | {100 * (a / sim[semarang, 'selalu_bertahap'] - 1):+.2f}% | {rp(rata[s])} | {100 * (rata[s] / rata['selalu_bertahap'] - 1):+.2f}% |")
    pilih, mak, tahap = rata["aturan_dengan_metode_terpilih"], rata["selalu_maksimum_di_awal"], rata["selalu_bertahap"]
    jumlah_hemat = sum(sim[d, "aturan_dengan_metode_terpilih"] < sim[d, "selalu_bertahap"] for d in {d for d, _ in sim})
    teks += ["", "Selisih negatif berarti lebih murah.", "", "## Kesimpulan",
             f"- Aturan dengan metode terpilih {'lebih murah' if pilih < tahap else 'tidak lebih murah'} daripada belanja bertahap pada rata-rata 12 daerah ({100 * (pilih / tahap - 1):+.2f}%), dan lebih murah di {jumlah_hemat} dari 12 daerah.",
             f"- Dibanding selalu membeli maksimum di awal, aturan {'lebih murah' if pilih < mak else 'tidak lebih murah'} ({100 * (pilih / mak - 1):+.2f}%).",
             "- Selisihnya kecil dan hanya dari 20 minggu; angka ini simulasi, bukan penghematan yang sudah terjadi.",
             "- Simulasi tidak memperhitungkan susut atau busuk, ongkos ke pasar, dan beda harga warung dengan harga PIHPS.", ""]
    (SINI / "saran-belanja.md").write_text("\n".join(teks), encoding="utf-8")
    con.close()
    print("\n".join(teks[teks.index(f"## Saran untuk Kota Semarang, minggu {rows[0][8]}"):]))


if __name__ == "__main__":
    main()
