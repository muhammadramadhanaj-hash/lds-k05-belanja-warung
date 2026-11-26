"""Mengukur kedua .xlsx: jumlah rumus, kecocokan nilai, dan apakah ringkasan ikut berubah
ketika satu harga di lembar Data diganti. Perlu LibreOffice (soffice) di PATH."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import load_workbook

AKAR = Path(__file__).resolve().parents[2]
SINI = Path(__file__).resolve().parent
RECALC = AKAR / ".claude" / "skills" / "xlsx" / "scripts" / "recalc.py"


def recalc_skill(berkas):
    hasil = subprocess.run([sys.executable, str(RECALC), str(berkas), "60"], capture_output=True, text=True)
    return json.loads(hasil.stdout)


def hitung_ulang(berkas):
    """Menghitung rumus lewat LibreOffice langsung (bukan bagian skill)."""
    keluar = Path(berkas).parent / "terhitung"
    subprocess.run([shutil.which("soffice"), "--headless", "--convert-to", "xlsx", "--outdir", str(keluar), str(berkas)],
                   check=True, capture_output=True, timeout=120)
    shutil.copy(keluar / Path(berkas).name, berkas)


def nilai(berkas):
    lembar = load_workbook(berkas, data_only=True)["Ringkasan"]
    return {r[0]: tuple(round(float(x), 2) for x in r[1:4])
            for r in lembar.iter_rows(min_row=2, max_row=6, values_only=True)}


with tempfile.TemporaryDirectory() as sementara:
    acuan = nilai(SINI / "tanpa-skill.xlsx")
    for nama in ["tanpa-skill.xlsx", "dengan-skill.xlsx"]:
        salinan = Path(sementara) / nama
        shutil.copy(SINI / nama, salinan)
        buku = load_workbook(salinan)
        rumus = sum(str(s.value).startswith("=") for r in buku["Ringkasan"].iter_rows() for s in r)
        if rumus:
            laporan = recalc_skill(salinan)
            print(nama, "recalc.py skill:", laporan.get("status") or laporan.get("error"))
            hitung_ulang(salinan)
        awal = nilai(salinan)
        print(f"{nama}: {rumus} rumus, nilai sama dengan hitungan pandas: {awal == acuan}")

        # Ubah satu harga: baris data pertama dibuat 999999
        buku = load_workbook(salinan)
        bahan = buku["Data"]["C2"].value
        buku["Data"]["D2"].value = 999999
        buku.save(salinan)
        if rumus:
            hitung_ulang(salinan)
        baru = nilai(salinan)
        print(f"{nama}: setelah satu harga diubah, tertinggi {bahan} = {baru[bahan][2]:,.0f}")
