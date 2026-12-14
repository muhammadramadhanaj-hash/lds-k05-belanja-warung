"""Menyiapkan batas wilayah Jawa Tengah dan DIY untuk peta dasbor.

    python etl/siapkan_peta.py geoBoundaries-IDN-ADM2_simplified.geojson

Berkas masukan: https://www.geoboundaries.org/api/current/gbOpen/IDN/ADM2/ (diunduh 14 Des 2026).
Sumber: BPS, World Food Programme, OCHA ROAP, lewat geoBoundaries. Lisensi CC BY 3.0 IGO.
Perubahan: hanya Jawa Tengah dan DIY, garis disederhanakan, Kepulauan Karimunjawa tidak digambar.
"""
import json
import math
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
JATENG = ["Banjarnegara", "Banyumas", "Batang", "Blora", "Boyolali", "Brebes", "Cilacap", "Demak", "Grobogan", "Jepara",
          "Karanganyar", "Kebumen", "Kendal", "Klaten", "Kota Magelang", "Kota Pekalongan", "Kota Salatiga",
          "Kota Semarang", "Kota Surakarta", "Kota Tegal", "Kudus", "Magelang", "Pati", "Pekalongan", "Pemalang",
          "Purbalingga", "Purworejo", "Rembang", "Semarang", "Sragen", "Sukoharjo", "Tegal", "Temanggung", "Wonogiri",
          "Wonosobo"]
DIY = ["Bantul", "Gunung Kidul", "Kota Yogyakarta", "Kulon Progo", "Sleman"]
LAIN = ["Hutan", "Wadung Kedungombo"]  # hutan dan waduk di Jawa Tengah
LEBAR, TOLERANSI = 1000, 0.7


def sederhana(titik, batas):
    """Douglas-Peucker tanpa rekursi."""
    simpan = {0, len(titik) - 1}
    antre = [(0, len(titik) - 1)]
    while antre:
        a, b = antre.pop()
        (x1, y1), (x2, y2) = titik[a], titik[b]
        panjang = math.hypot(x2 - x1, y2 - y1)
        jauh, pilih = 0.0, None
        for i in range(a + 1, b):
            x, y = titik[i]
            j = abs((x2 - x1) * (y1 - y) - (x1 - x) * (y2 - y1)) / panjang if panjang else math.hypot(x - x1, y - y1)
            if j > jauh:
                jauh, pilih = j, i
        if jauh > batas:
            simpan.add(pilih)
            antre += [(a, pilih), (pilih, b)]
    return [titik[i] for i in sorted(simpan)]


def pusat(cincin):
    luas = x = y = 0.0
    for (x1, y1), (x2, y2) in zip(cincin, cincin[1:] + cincin[:1]):
        s = x1 * y2 - x2 * y1
        luas += s
        x += (x1 + x2) * s
        y += (y1 + y2) * s
    return abs(luas), x / (3 * luas), y / (3 * luas)


def main():
    geo = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    wilayah = {}
    for f in geo["features"]:
        nama = f["properties"]["shapeName"]
        g = f["geometry"]
        bagian = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        titik = [p for pg in bagian for p in pg[0]]
        x, y = sum(p[0] for p in titik) / len(titik), sum(p[1] for p in titik) / len(titik)
        if nama in JATENG + DIY + LAIN and 108.4 < x < 111.8 and -8.4 < y < -5.6:
            wilayah.setdefault(nama, []).extend(pg[0] for pg in bagian if min(p[1] for p in pg[0]) < -6.2)
    hilang = set(JATENG + DIY) - set(wilayah)
    if hilang:
        raise SystemExit(f"Wilayah tidak ditemukan: {sorted(hilang)}")

    semua = [p for cincin in wilayah.values() for c in cincin for p in c]
    lon0, lon1 = min(p[0] for p in semua), max(p[0] for p in semua)
    lat0, lat1 = min(p[1] for p in semua), max(p[1] for p in semua)
    rapat = math.cos(math.radians((lat0 + lat1) / 2))
    skala = LEBAR / ((lon1 - lon0) * rapat)
    hasil = []
    for nama, cincin in sorted(wilayah.items()):
        jalur, terbesar = "", (0, 0, 0)
        for c in cincin:
            p = [((lon - lon0) * rapat * skala, (lat1 - lat) * skala) for lon, lat in c]
            p = sederhana(p, TOLERANSI)
            if len(p) < 4:
                continue
            jalur += "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in p) + "Z"
            terbesar = max(terbesar, pusat(p))
        jenis = "jateng" if nama in JATENG else "diy" if nama in DIY else "lain"
        hasil.append({"nama": nama, "jenis": jenis, "d": jalur, "x": round(terbesar[1], 1), "y": round(terbesar[2], 1)})
    keluar = {
        "sumber": "BPS, WFP, OCHA ROAP lewat geoBoundaries (www.geoboundaries.org), CC BY 3.0 IGO. Disederhanakan.",
        "lebar": LEBAR,
        "tinggi": round((lat1 - lat0) * skala),
        "wilayah": hasil,
    }
    tujuan = AKAR / "data" / "sumber" / "peta-jateng.json"
    tujuan.write_text(json.dumps(keluar, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")
    print(f"{tujuan.name}: {len(hasil)} wilayah, tinggi {keluar['tinggi']}, {tujuan.stat().st_size} byte")


if __name__ == "__main__":
    main()
