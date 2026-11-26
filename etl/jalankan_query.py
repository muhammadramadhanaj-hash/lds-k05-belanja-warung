"""Menjalankan sql/mutu.sql dan semua query, lalu menyimpan hasilnya ke sql/hasil/."""
import csv
import re
import sqlite3
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
DB = AKAR / "harga.sqlite"
HASIL = AKAR / "sql" / "hasil"


def simpan(con, sql, nama):
    kursor = con.execute(sql)
    baris = kursor.fetchall()
    with open(HASIL / f"{nama}.csv", "w", encoding="utf-8", newline="") as f:
        penulis = csv.writer(f, lineterminator="\n")
        penulis.writerow([k[0] for k in kursor.description])
        penulis.writerows(baris)
    print(f"{nama}: {len(baris)} baris")


def main():
    if not DB.exists():
        sys.exit("harga.sqlite belum ada. Jalankan dulu: python etl/muat.py")
    HASIL.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
    try:
        # mutu.sql berisi beberapa query, masing-masing diawali baris "-- name: ..."
        bagian = re.split(r"^-- name: (\S+)\s*$", (AKAR / "sql" / "mutu.sql").read_text(encoding="utf-8"), flags=re.M)
        for nama, sql in zip(bagian[1::2], bagian[2::2]):
            simpan(con, sql.strip().rstrip(";"), nama)
        for folder in ["deskriptif", "diagnostik"]:
            for berkas in sorted((AKAR / "sql" / folder).glob("*.sql")):
                simpan(con, berkas.read_text(encoding="utf-8").strip().rstrip(";"), berkas.stem)
    finally:
        con.close()


if __name__ == "__main__":
    main()
