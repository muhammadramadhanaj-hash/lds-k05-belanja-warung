"""Menyusun CSV siap muat di data/sumber/ dari hasil unduhan PIHPS di data/mentah/.

Hanya perlu dijalankan saat data diperbarui. hari_libur.csv diketik dari siaran pers
Kemenko PMK dan tidak disentuh skrip ini.
"""
import csv
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
MENTAH = AKAR / "data" / "mentah" / "harga_jateng_2025_2026.csv"
SUMBER = AKAR / "data" / "sumber"


def tulis(nama, kolom, baris):
    with open(SUMBER / nama, "w", encoding="utf-8", newline="") as berkas:
        penulis = csv.writer(berkas, lineterminator="\n")
        penulis.writerow(kolom)
        penulis.writerows(baris)
    print(nama, len(baris))


def main():
    with open(MENTAH, encoding="utf-8-sig", newline="") as berkas:
        data = list(csv.DictReader(berkas))
    daerah = sorted({(int(r["kode_daerah"]), r["daerah"]) for r in data})
    komoditas = sorted({(r["kode_komoditas"], r["nama_komoditas"], r["satuan"]) for r in data})
    harga = [(r["tanggal"], r["kode_daerah"], r["kode_komoditas"], r["harga"]) for r in data]
    SUMBER.mkdir(parents=True, exist_ok=True)
    tulis("daerah.csv", ["kode_daerah", "nama"], daerah)
    tulis("komoditas.csv", ["kode_komoditas", "nama", "satuan"], komoditas)
    tulis("harga.csv", ["tanggal", "kode_daerah", "kode_komoditas", "harga"], harga)


if __name__ == "__main__":
    main()
