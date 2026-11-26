"""Tugas uji: PDF ringkasan sql/hasil/D3-ringkasan-bahan.csv. Cara langsung, tanpa panduan skill."""
import csv
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

AKAR = Path(__file__).resolve().parents[2]
SINI = Path(__file__).resolve().parent

with open(AKAR / "sql" / "hasil" / "D3-ringkasan-bahan.csv", encoding="utf-8") as f:
    baris = list(csv.reader(f))

c = canvas.Canvas(str(SINI / "tanpa-skill.pdf"), pagesize=A4)
c.setFont("Helvetica", 10)
for i, r in enumerate(baris):
    c.drawString(40, A4[1] - 60 - 16 * i, "  |  ".join(r))
c.save()
