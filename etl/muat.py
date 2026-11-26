"""Membangun harga.sqlite dari nol: hapus, buat tabel, muat CSV, bersihkan, hitung.

Hanya memakai pustaka bawaan Python.
"""
import csv
import sqlite3
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
DB = AKAR / "harga.sqlite"
MUATAN = [
    # (berkas CSV, tabel tujuan); urutan mengikuti rujukan antar-tabel
    ("daerah.csv", "daerah"),
    ("komoditas.csv", "komoditas"),
    ("hari_libur.csv", "hari_libur"),
    ("harga.csv", "harga_mentah"),
]


def muat_csv(con, berkas, tabel):
    with open(AKAR / "data" / "sumber" / berkas, encoding="utf-8-sig", newline="") as f:
        pembaca = csv.reader(f)
        kolom = next(pembaca)
        tanda = ",".join("?" * len(kolom))
        con.executemany(f"INSERT INTO {tabel} ({','.join(kolom)}) VALUES ({tanda})", pembaca)


def main():
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    try:
        con.executescript((AKAR / "skema" / "skema.sql").read_text(encoding="utf-8"))
        for berkas, tabel in MUATAN:
            muat_csv(con, berkas, tabel)
        con.executescript((AKAR / "etl" / "bersihkan.sql").read_text(encoding="utf-8"))
        con.commit()
        if con.execute("PRAGMA foreign_key_check").fetchall():
            sys.exit("GAGAL: ada rujukan antar-tabel yang tidak ditemukan.")
        for tabel in ["daerah", "komoditas", "kalender", "hari_libur", "harga_mentah", "harga"]:
            n = con.execute(f"SELECT COUNT(*) FROM {tabel}").fetchone()[0]
            print(tabel, n)
    finally:
        con.close()


if __name__ == "__main__":
    main()
