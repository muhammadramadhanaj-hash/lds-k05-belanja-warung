"""Tugas uji: ringkasan harga Kota Semarang per bahan dalam .xlsx. Cara langsung dengan pandas."""
from pathlib import Path

import pandas as pd

AKAR = Path(__file__).resolve().parents[2]
SINI = Path(__file__).resolve().parent

data = pd.read_csv(AKAR / "data" / "sampel" / "harga_semarang_sampel.csv")
ringkas = data.groupby("nama_komoditas")["harga"].agg(["mean", "min", "max"]).reset_index()
with pd.ExcelWriter(SINI / "tanpa-skill.xlsx", engine="openpyxl") as tulis:
    data.to_excel(tulis, sheet_name="Data", index=False)
    ringkas.to_excel(tulis, sheet_name="Ringkasan", index=False)
