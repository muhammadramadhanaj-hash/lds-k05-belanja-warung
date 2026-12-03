"""Prediksi harga rata-rata mingguan: pembanding sederhana dan regresi linear.

Pemisahan menurut waktu (tidak diacak), berdasarkan minggu yang diprediksi:
  latih      : sampai minggu 29 Juni 2026
  validasi   : 20 minggu terakhir masa latih (16 Feb - 29 Jun 2026), untuk memilih metode
  uji        : 6 Juli - 16 November 2026 (20 minggu), hanya untuk melaporkan
Jalankan setelah etl/muat.py:  python model/latih.py
"""
import csv
import sqlite3
from datetime import date, timedelta
from pathlib import Path

import numpy as np

AKAR = Path(__file__).resolve().parent.parent
DB = AKAR / "harga.sqlite"
HASIL = AKAR / "model" / "hasil"
AWAL_VALIDASI = "2026-02-16"
AWAL_UJI = "2026-07-06"
AKHIR_UJI = "2026-11-16"


def geser(minggu, n):
    return (date.fromisoformat(minggu) + timedelta(weeks=n)).isoformat()


def susun(con):
    """Satu contoh = (daerah, bahan, minggu t) dengan target minggu t+1."""
    harga = {(r[0], r[1], r[2]): r[3] for r in con.execute(
        "SELECT kode_daerah, kode_komoditas, awal_minggu, rata FROM harga_mingguan")}
    libur = {r[0] for r in con.execute(
        "SELECT DISTINCT k.awal_minggu FROM hari_libur l JOIN kalender k USING (tanggal)")}
    daerah = sorted({k[0] for k in harga})
    bahan = sorted({k[1] for k in harga})
    minggu = sorted({k[2] for k in harga})
    contoh = []
    for b in bahan:
        for i in range(3, len(minggu)):
            t, depan = minggu[i], geser(minggu[i], 1)
            # daerah yang kehilangan satu minggu penuh dalam 4 minggu terakhir dilewati
            lengkap = [d for d in daerah if all((d, b, minggu[i - j]) in harga for j in range(4))]
            ubah = {d: np.log(harga[d, b, t] / harga[d, b, minggu[i - 1]]) for d in lengkap}
            if not ubah:
                continue
            rata_ubah = float(np.mean(list(ubah.values())))
            for d in lengkap:
                p = harga[d, b, t]
                rata4 = np.mean([harga[d, b, minggu[i - j]] for j in range(4)])
                aktual = harga.get((d, b, depan))
                contoh.append(dict(
                    daerah=d, bahan=b, t=t, depan=depan, p=p, aktual=aktual,
                    x=[1.0, ubah[d], float(np.log(p / rata4)), rata_ubah,
                       float(depan in libur), float(geser(depan, 1) in libur)],
                    y=None if aktual is None else float(np.log(aktual / p))))
    return contoh, minggu


def latih(data):
    x = np.array([c["x"] for c in data])
    y = np.array([c["y"] for c in data])
    return np.linalg.lstsq(x, y, rcond=None)[0]


def tebak(koef, c):
    return float(c["p"] * np.exp(np.dot(koef, c["x"])))


def mae(pasangan):
    return float(np.mean([abs(a - b) for a, b in pasangan]))


def main():
    con = sqlite3.connect(DB)
    contoh, minggu = susun(con)
    # Minggu terakhir pada data belum penuh; tidak dipakai sebagai target.
    terakhir = minggu[-1]
    penuh = [c for c in contoh if c["aktual"] is not None and c["depan"] < terakhir]
    bahan = sorted({c["bahan"] for c in contoh})

    con.executescript("""
        DROP TABLE IF EXISTS prediksi_uji; DROP TABLE IF EXISTS evaluasi;
        DROP TABLE IF EXISTS pilihan_metode; DROP TABLE IF EXISTS prediksi_depan;
        CREATE TABLE prediksi_uji (awal_minggu TEXT, kode_daerah INTEGER, kode_komoditas TEXT,
            harga_minggu_sebelumnya REAL, aktual REAL, baseline REAL, model REAL,
            PRIMARY KEY (awal_minggu, kode_daerah, kode_komoditas));
        CREATE TABLE pilihan_metode (kode_komoditas TEXT PRIMARY KEY, mae_validasi_baseline REAL,
            mae_validasi_model REAL, dipakai TEXT);
        CREATE TABLE evaluasi (kode_komoditas TEXT, kode_daerah INTEGER, jumlah_minggu INTEGER,
            mae_baseline REAL, mae_model REAL);
        CREATE TABLE prediksi_depan (awal_minggu TEXT, kode_daerah INTEGER, kode_komoditas TEXT,
            harga_terakhir REAL, prediksi REAL, batas_bawah REAL, batas_atas REAL, metode TEXT,
            PRIMARY KEY (kode_daerah, kode_komoditas));
    """)

    for b in bahan:
        data = [c for c in penuh if c["bahan"] == b]
        sebelum = [c for c in data if c["depan"] < AWAL_VALIDASI]
        validasi = [c for c in data if AWAL_VALIDASI <= c["depan"] < AWAL_UJI]
        koef_v = latih(sebelum)
        v_base = mae([(c["aktual"], c["p"]) for c in validasi])
        v_model = mae([(c["aktual"], tebak(koef_v, c)) for c in validasi])
        dipakai = "model" if v_model < v_base else "baseline"
        con.execute("INSERT INTO pilihan_metode VALUES (?,?,?,?)", (b, v_base, v_model, dipakai))

        koef = latih([c for c in data if c["depan"] < AWAL_UJI])
        uji = [c for c in data if AWAL_UJI <= c["depan"] <= AKHIR_UJI]
        con.executemany("INSERT INTO prediksi_uji VALUES (?,?,?,?,?,?,?)",
                        [(c["depan"], c["daerah"], b, c["p"], c["aktual"], c["p"], tebak(koef, c)) for c in uji])

        # Prediksi minggu depan: dilatih ulang pada semua minggu penuh.
        akhir = latih(data)
        rasio = [c["aktual"] / (tebak(akhir, c) if dipakai == "model" else c["p"]) for c in data]
        bawah, atas = np.percentile(rasio, [10, 90])
        for c in [c for c in contoh if c["bahan"] == b and c["t"] == terakhir]:
            nilai = tebak(akhir, c) if dipakai == "model" else c["p"]
            con.execute("INSERT INTO prediksi_depan VALUES (?,?,?,?,?,?,?,?)",
                        (c["depan"], c["daerah"], b, c["p"], nilai, nilai * bawah, nilai * atas, dipakai))

    # MAE per bahan per daerah; kode_daerah NULL = gabungan semua daerah.
    con.execute("""INSERT INTO evaluasi
        SELECT kode_komoditas, kode_daerah, COUNT(*), AVG(ABS(aktual - baseline)), AVG(ABS(aktual - model))
        FROM prediksi_uji GROUP BY kode_komoditas, kode_daerah""")
    con.execute("""INSERT INTO evaluasi
        SELECT kode_komoditas, NULL, COUNT(*), AVG(ABS(aktual - baseline)), AVG(ABS(aktual - model))
        FROM prediksi_uji GROUP BY kode_komoditas""")
    con.commit()
    tulis_laporan(con)
    con.close()


def ekspor(con, nama, sql):
    kursor = con.execute(sql)
    with open(HASIL / nama, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow([k[0] for k in kursor.description])
        w.writerows(kursor.fetchall())


def rp(x):
    return f"{x:,.0f}".replace(",", ".")


def tulis_laporan(con):
    HASIL.mkdir(parents=True, exist_ok=True)
    ekspor(con, "mae-per-daerah.csv", """SELECT k.nama AS komoditas, COALESCE(d.nama, 'Semua daerah') AS daerah,
        e.jumlah_minggu AS pengamatan, ROUND(e.mae_baseline, 1) AS mae_baseline, ROUND(e.mae_model, 1) AS mae_model
        FROM evaluasi e JOIN komoditas k USING (kode_komoditas) LEFT JOIN daerah d USING (kode_daerah)
        ORDER BY k.nama, d.nama""")
    ekspor(con, "prediksi-uji.csv", """SELECT p.awal_minggu, d.nama AS daerah, k.nama AS komoditas,
        ROUND(p.aktual, 2) AS aktual, ROUND(p.baseline, 2) AS baseline, ROUND(p.model, 2) AS model
        FROM prediksi_uji p JOIN daerah d USING (kode_daerah) JOIN komoditas k USING (kode_komoditas)
        ORDER BY p.awal_minggu, d.nama, k.nama""")
    ekspor(con, "prediksi-minggu-depan.csv", """SELECT p.awal_minggu, d.nama AS daerah, k.nama AS komoditas,
        ROUND(p.harga_terakhir) AS harga_terakhir, ROUND(p.prediksi) AS prediksi,
        ROUND(p.batas_bawah) AS batas_bawah, ROUND(p.batas_atas) AS batas_atas, p.metode
        FROM prediksi_depan p JOIN daerah d USING (kode_daerah) JOIN komoditas k USING (kode_komoditas)
        ORDER BY d.nama, k.nama""")

    baris = con.execute("""SELECT k.nama, e.mae_baseline, e.mae_model, p.mae_validasi_baseline,
        p.mae_validasi_model, p.dipakai,
        (SELECT SUM(x.mae_model < x.mae_baseline) FROM evaluasi x
          WHERE x.kode_komoditas = e.kode_komoditas AND x.kode_daerah IS NOT NULL)
        FROM evaluasi e JOIN pilihan_metode p USING (kode_komoditas) JOIN komoditas k USING (kode_komoditas)
        WHERE e.kode_daerah IS NULL ORDER BY k.nama""").fetchall()
    teks = [
        "# Hasil Evaluasi Model", "",
        "Dibuat otomatis oleh `model/latih.py`. Jangan diubah manual.", "",
        "## Rancangan",
        "- **Target:** harga rata-rata minggu depan, rupiah per kg, per daerah dan bahan.",
        "- **Pemisahan menurut waktu:** latih sampai minggu 29 Juni 2026; uji 6 Juli sampai 16 November 2026 (20 minggu). Data uji tidak dipakai melatih maupun memilih metode.",
        "- **Validasi:** 16 Februari sampai 29 Juni 2026, dipakai memilih model atau pembanding untuk tiap bahan.",
        "- **Pembanding (baseline):** harga minggu depan sama dengan rata-rata minggu ini.",
        "- **Model:** regresi linear atas perubahan log harga. Masukan: perubahan minggu terakhir, jarak dari rata-rata 4 minggu, rata-rata perubahan 12 daerah, ada libur pada minggu yang diprediksi, ada libur pada minggu sesudahnya. Satu model per bahan untuk semua daerah.",
        "- **Metrik:** MAE, rata-rata selisih mutlak prediksi dan kenyataan (Rp/kg).", "",
        "## Hasil pada data uji (semua daerah)", "",
        "| Bahan | MAE baseline | MAE model | Selisih model | Daerah yang modelnya lebih baik | MAE validasi (baseline / model) | Dipakai |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for nama, base, model, vb, vm, dipakai, menang in baris:
        teks.append(f"| {nama} | {rp(base)} | {rp(model)} | {100 * (model / base - 1):+.1f}% | {menang} dari 12 | {rp(vb)} / {rp(vm)} | {dipakai} |")
    teks += ["", "Selisih negatif berarti kesalahan model lebih kecil.", "", "## Kesimpulan"]
    for nama, base, model, vb, vm, dipakai, menang in baris:
        hasil = "lebih baik daripada" if model < base else "kalah dari"
        catatan = ""
        if (dipakai == "model") != (model < base):
            catatan = " Pilihan dari masa validasi tidak sejalan dengan hasil uji; pilihan tidak diubah agar data uji tetap murni."
        teks.append(f"- **{nama}:** pada data uji model {hasil} pembanding ({rp(model)} berbanding {rp(base)}). Yang dipakai: {dipakai}.{catatan}")
    teks += ["", "Rincian per daerah: [hasil/mae-per-daerah.csv](hasil/mae-per-daerah.csv).", "",
             "## Keterbatasan",
             "- Hanya 20 minggu uji, dan harga antar-daerah bergerak bersamaan sehingga 240 pengamatan per bahan tidak saling bebas.",
             "- Koefisien tidak dilatih ulang selama masa uji.",
             "- Rentang prediksi minggu depan diambil dari persentil 10 dan 90 kesalahan masa latih; cakupannya belum diuji.",
             "- Prediksi minggu depan memakai minggu terakhir pada data, yang bisa belum penuh. Pembaruan mingguan dinilai terpisah di evaluasi-ulang.csv.", ""]
    (AKAR / "model" / "hasil-evaluasi.md").write_text("\n".join(teks), encoding="utf-8")
    print("\n".join(teks[10:24]))


if __name__ == "__main__":
    main()
