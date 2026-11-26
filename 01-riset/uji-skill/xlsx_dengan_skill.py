"""Tugas uji yang sama, mengikuti SKILL.md xlsx: rumus (bukan angka tertanam), font Arial,
format angka di setiap rumus, MINIFS/MAXIFS dengan awalan _xlfn, sumber dicatat."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font

AKAR = Path(__file__).resolve().parents[2]
SINI = Path(__file__).resolve().parent

with open(AKAR / "data" / "sampel" / "harga_semarang_sampel.csv", encoding="utf-8-sig") as f:
    baris = list(csv.reader(f))

buku = Workbook()
data = buku.active
data.title = "Data"
for i, r in enumerate(baris):
    data.append(r if i == 0 else r[:3] + [int(r[3])] + r[4:])

ringkas = buku.create_sheet("Ringkasan")
ringkas.append(["nama_komoditas", "rata_rata", "terendah", "tertinggi"])
akhir = len(baris)
nama = f"Data!$C$2:$C${akhir}"
harga = f"Data!$D$2:$D${akhir}"
for i, bahan in enumerate(sorted({r[2] for r in baris[1:]}), start=2):
    ringkas.append([bahan,
                    f"=AVERAGEIFS({harga},{nama},A{i})",
                    f"=_xlfn.MINIFS({harga},{nama},A{i})",
                    f"=_xlfn.MAXIFS({harga},{nama},A{i})"])
    for kolom in "BCD":
        ringkas[f"{kolom}{i}"].number_format = "#,##0"
ringkas.append([])
ringkas.append(["Sumber: PIHPS Nasional, Bank Indonesia; Kota Semarang, 1 September sampai 26 November 2026."])

for lembar in buku:
    for r in lembar.iter_rows():
        for sel in r:
            sel.font = Font(name="Arial", bold=sel.row == 1)
    lembar.column_dimensions["A"].width = 30
    for kolom in "BCD":
        lembar.column_dimensions[kolom].width = 18
buku.save(SINI / "dengan-skill.xlsx")
