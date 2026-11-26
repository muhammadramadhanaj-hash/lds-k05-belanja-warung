"""Mengukur kedua PDF: jumlah teks yang keluar halaman dan kelengkapan nilai."""
import csv
from pathlib import Path

from pypdf import PdfReader
from reportlab.pdfbase.pdfmetrics import stringWidth

AKAR = Path(__file__).resolve().parents[2]
SINI = Path(__file__).resolve().parent

with open(AKAR / "sql" / "hasil" / "D3-ringkasan-bahan.csv", encoding="utf-8") as f:
    baris = list(csv.reader(f))
nilai = [x for r in baris[1:] for x in r[1:]]

for nama in ["tanpa-skill.pdf", "dengan-skill.pdf"]:
    halaman = PdfReader(SINI / nama).pages
    teks = "\n".join(h.extract_text() for h in halaman)
    ada = sum(v in teks for v in nilai)
    print(f"{nama}: {len(halaman)} halaman, nilai terbaca {ada}/{len(nilai)}")

lebar = 595.3  # A4 tegak, dalam point
lewat = sum(40 + stringWidth("  |  ".join(r), "Helvetica", 10) > lebar for r in baris)
print(f"tanpa-skill.pdf: {lewat} dari {len(baris)} baris melewati tepi kanan halaman")
