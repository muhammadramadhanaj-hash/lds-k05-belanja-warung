"""Evaluasi ulang model pada minggu yang baru masuk, lalu prediksi minggu depan.

Aturan tindak lanjut: bila model satu bahan kalah dari pembanding (sama dengan minggu ini)
dua minggu berturut-turut, model bahan itu dilatih ulang sampai minggu terakhir yang dinilai.
Koefisien disimpan di model/koefisien.json dan hasil penilaian di model/evaluasi-ulang.csv.
Dijalankan setelah model/latih.py.
"""
import csv
import json
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import latih  # noqa: E402

KOEF = latih.AKAR / "model" / "koefisien.json"
EVALUASI = latih.AKAR / "model" / "evaluasi-ulang.csv"
# Koefisien awal dilatih sampai minggu 23 November 2026; minggu sesudahnya adalah data baru.
LATIH_AWAL = "2026-11-23"
KOLOM = ["awal_minggu", "kode_komoditas", "jumlah_daerah", "mae_model", "mae_baseline", "koefisien_dilatih_sampai", "catatan"]


def main():
    con = sqlite3.connect(latih.DB)
    contoh, minggu = latih.susun(con)
    data_sampai = date.fromisoformat(con.execute("SELECT MAX(tanggal) FROM harga").fetchone()[0])
    # Minggu dianggap penuh bila data sudah mencapai hari Jumatnya.
    penuh = lambda m: date.fromisoformat(m) + timedelta(days=4) <= data_sampai
    bahan = sorted({c["bahan"] for c in contoh})
    berisi = [c for c in contoh if c["aktual"] is not None and penuh(c["depan"])]

    def latih_sampai(b, batas):
        return latih.latih([c for c in berisi if c["bahan"] == b and c["depan"] <= batas])

    koef = json.loads(KOEF.read_text(encoding="utf-8")) if KOEF.exists() else {}
    for b in bahan:
        if b not in koef:
            koef[b] = {"koef": latih_sampai(b, LATIH_AWAL).tolist(), "dilatih_sampai": LATIH_AWAL}
    riwayat = []
    if EVALUASI.exists():
        with open(EVALUASI, encoding="utf-8", newline="") as f:
            riwayat = list(csv.DictReader(f))
    sudah = {(r["awal_minggu"], r["kode_komoditas"]) for r in riwayat}

    for m in sorted({c["depan"] for c in berisi if c["depan"] > LATIH_AWAL}):
        for b in bahan:
            if (m, b) in sudah:
                continue
            uji = [c for c in berisi if c["bahan"] == b and c["depan"] == m]
            if not uji:
                continue
            model = latih.mae([(c["aktual"], latih.tebak(koef[b]["koef"], c)) for c in uji])
            dasar = latih.mae([(c["aktual"], c["p"]) for c in uji])
            baris = dict(awal_minggu=m, kode_komoditas=b, jumlah_daerah=len(uji), mae_model=f"{model:.1f}",
                         mae_baseline=f"{dasar:.1f}", koefisien_dilatih_sampai=koef[b]["dilatih_sampai"], catatan="")
            sebelum = [r for r in riwayat if r["kode_komoditas"] == b]
            if (model > dasar and sebelum and not sebelum[-1]["catatan"]
                    and float(sebelum[-1]["mae_model"]) > float(sebelum[-1]["mae_baseline"])):
                koef[b] = {"koef": latih_sampai(b, m).tolist(), "dilatih_sampai": m}
                baris["catatan"] = "kalah dua minggu berturut-turut; dilatih ulang"
            riwayat.append(baris)

    KOEF.write_text(json.dumps(koef, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    with open(EVALUASI, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=KOLOM, lineterminator="\n")
        w.writeheader()
        w.writerows(riwayat)

    # Prediksi minggu depan memakai koefisien yang sama dengan yang dinilai.
    dipakai = dict(con.execute("SELECT kode_komoditas, dipakai FROM pilihan_metode"))
    con.execute("DELETE FROM prediksi_depan")
    for b in bahan:
        k = koef[b]["koef"]
        latihan = [c for c in berisi if c["bahan"] == b]
        tebakan = lambda c: latih.tebak(k, c) if dipakai[b] == "model" else c["p"]
        bawah, atas = np.percentile([c["aktual"] / tebakan(c) for c in latihan], [10, 90])
        for c in [c for c in contoh if c["bahan"] == b and c["t"] == minggu[-1]]:
            nilai = tebakan(c)
            con.execute("INSERT INTO prediksi_depan VALUES (?,?,?,?,?,?,?,?)",
                        (c["depan"], c["daerah"], b, c["p"], nilai, nilai * bawah, nilai * atas, dipakai[b]))
    con.executescript("""DROP TABLE IF EXISTS evaluasi_ulang;
        CREATE TABLE evaluasi_ulang (awal_minggu TEXT, kode_komoditas TEXT, jumlah_daerah INTEGER,
            mae_model REAL, mae_baseline REAL, koefisien_dilatih_sampai TEXT, catatan TEXT,
            PRIMARY KEY (awal_minggu, kode_komoditas));""")
    con.executemany("INSERT INTO evaluasi_ulang VALUES (?,?,?,?,?,?,?)", [[r[k] for k in KOLOM] for r in riwayat])
    con.commit()
    latih.ekspor(con, "prediksi-minggu-depan.csv", """SELECT p.awal_minggu, d.nama AS daerah, k.nama AS komoditas,
        ROUND(p.harga_terakhir) AS harga_terakhir, ROUND(p.prediksi) AS prediksi,
        ROUND(p.batas_bawah) AS batas_bawah, ROUND(p.batas_atas) AS batas_atas, p.metode
        FROM prediksi_depan p JOIN daerah d USING (kode_daerah) JOIN komoditas k USING (kode_komoditas)
        ORDER BY d.nama, k.nama""")
    con.close()
    print("minggu dinilai:", len({r["awal_minggu"] for r in riwayat}))


if __name__ == "__main__":
    main()
