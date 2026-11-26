"""Tugas uji yang sama, mengikuti panduan skill pdf (SKILL.md: membuat PDF dengan reportlab Platypus)."""
import csv
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

AKAR = Path(__file__).resolve().parents[2]
SINI = Path(__file__).resolve().parent

with open(AKAR / "sql" / "hasil" / "D3-ringkasan-bahan.csv", encoding="utf-8") as f:
    baris = list(csv.reader(f))

gaya = getSampleStyleSheet()
kecil = gaya["BodyText"]
judul = ["Komoditas", "Rata-rata (Rp)", "Terendah (Rp)", "Tertinggi (Rp)",
         "Perubahan mingguan rata-rata (%)", "Minggu naik di atas 10% (%)"]
isi = [[Paragraph(x, kecil) for x in judul]] + [[Paragraph(x, kecil) for x in r] for r in baris[1:]]
tabel = Table(isi, colWidths=[170, 90, 90, 90, 130, 130], repeatRows=1)
tabel.setStyle(TableStyle([
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
]))
dok = SimpleDocTemplate(str(SINI / "dengan-skill.pdf"), pagesize=landscape(A4))
dok.build([Paragraph("Ringkasan harga per bahan, 1 Januari 2025 sampai 26 November 2026", gaya["Title"]),
           Spacer(1, 12), tabel, Spacer(1, 12),
           Paragraph("Sumber: PIHPS Nasional, Bank Indonesia. Query D3.", kecil)])
