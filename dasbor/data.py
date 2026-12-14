"""Mengambil semua isi dasbor dari harga.sqlite, log, dan query di sql/diagnostik."""
import json
import sqlite3
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
DB = AKAR / "harga.sqlite"
TEMPLAT = Path(__file__).resolve().parent / "templat.html"


def kumpulkan(con):
    q = lambda sql, *a: con.execute(sql, a).fetchall()
    sql = lambda nama: (AKAR / "sql" / "diagnostik" / nama).read_text(encoding="utf-8").strip().rstrip(";")
    daerah = q("SELECT kode_daerah, nama FROM daerah ORDER BY nama")
    bahan = q("SELECT kode_komoditas, nama FROM komoditas")
    tanggal = [r[0] for r in q("SELECT DISTINCT tanggal FROM harga ORDER BY tanggal")]
    pekan = [r[0] for r in q("SELECT DISTINCT awal_minggu FROM harga_mingguan ORDER BY awal_minggu")]
    it = {t: i for i, t in enumerate(tanggal)}
    ip = {t: i for i, t in enumerate(pekan)}
    harian, mingguan = {}, {}
    for t, d, k, h in q("SELECT tanggal, kode_daerah, kode_komoditas, harga FROM harga_analisis"):
        harian.setdefault(f"{d}|{k}", [None] * len(tanggal))[it[t]] = h
    for t, d, k, rata in q("SELECT awal_minggu, kode_daerah, kode_komoditas, rata FROM harga_mingguan"):
        mingguan.setdefault(f"{d}|{k}", [None] * len(pekan))[ip[t]] = round(rata)
    uji = {}
    for d, k, t, a, b, m in q("SELECT kode_daerah, kode_komoditas, awal_minggu, aktual, baseline, model "
                              "FROM prediksi_uji ORDER BY awal_minggu"):
        uji.setdefault(f"{d}|{k}", []).append([t, round(a), round(b), round(m)])
    log = AKAR / "log" / "pembaruan.md"
    baris_log = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    return {
        "daerah": daerah,
        "bahan": bahan,
        "tanggal": tanggal,
        "pekan": pekan,
        "harian": harian,
        "mingguan": mingguan,
        "libur": q("SELECT tanggal, nama FROM hari_libur ORDER BY tanggal"),
        "g1": q(sql("G1-menjelang-libur.sql")),
        "g2": q(sql("G2-naik-serentak.sql")),
        "depan": {f"{r[0]}|{r[1]}": r[2:] for r in q(
            "SELECT kode_daerah, kode_komoditas, awal_minggu, harga_terakhir, prediksi, batas_bawah, batas_atas, metode "
            "FROM prediksi_depan")},
        "evaluasi": {f"{r[0]}|{r[1]}": r[2:] for r in q(
            "SELECT IFNULL(kode_daerah, 0), kode_komoditas, jumlah_minggu, mae_baseline, mae_model FROM evaluasi")},
        "uji": uji,
        "ulang": q("SELECT awal_minggu, kode_komoditas, mae_model, mae_baseline, catatan FROM evaluasi_ulang ORDER BY 1"),
        "peta": json.loads((AKAR / "data" / "sumber" / "peta-jateng.json").read_text(encoding="utf-8")),
        "janggal": q("SELECT h.tanggal, d.nama, k.nama, h.harga FROM harga h JOIN daerah d USING (kode_daerah) "
                     "JOIN komoditas k USING (kode_komoditas) WHERE h.janggal = 1 ORDER BY 1"),
        "baris": q("SELECT COUNT(*) FROM harga")[0][0],
        "log": [[s.strip() for s in b.strip().strip("|").split("|")] for b in baris_log if b.startswith("| 20")],
    }


def halaman():
    """HTML lengkap dengan data terbaru. Bisa dibuka tanpa internet."""
    con = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
    try:
        data = kumpulkan(con)
    finally:
        con.close()
    isi = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return TEMPLAT.read_text(encoding="utf-8").replace("/*DATA*/null", isi)
