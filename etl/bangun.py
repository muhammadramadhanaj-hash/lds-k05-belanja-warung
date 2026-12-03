"""Membangun seluruh sistem dari data yang ada di repo: database, model, evaluasi ulang, saran.

    python etl/bangun.py
"""
import sys

from perbarui import bangun

if __name__ == "__main__":
    bangun()
    print("Selesai. Jalankan dasbor: python dasbor/app.py", file=sys.stdout)
