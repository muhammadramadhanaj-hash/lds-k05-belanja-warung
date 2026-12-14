"""Membuat dasbor menyala sendiri (tersembunyi) setiap kali masuk Windows, di http://127.0.0.1:8501

py scripts/pasang_otomatis.py           pasang dan nyalakan sekarang
py scripts/pasang_otomatis.py --lepas   hapus; server yang sedang jalan berhenti saat keluar dari Windows
"""
import os
import subprocess
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
PEMICU = Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs/Startup/Dasbor Warung.cmd"


def main():
    if "--lepas" in sys.argv:
        PEMICU.unlink(missing_ok=True)
        print("Nyala otomatis sudah dilepas.")
        return
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    if not pythonw.exists():
        raise SystemExit("pythonw.exe tidak ditemukan.")
    if not (AKAR / "harga.sqlite").exists():
        subprocess.run([sys.executable, str(AKAR / "etl" / "bangun.py")], check=True, cwd=AKAR)
    aplikasi = AKAR / "dasbor" / "app.py"
    PEMICU.write_text(f'@echo off\nstart "" "{pythonw}" "{aplikasi}"\n', encoding="mbcs")
    # kalau server sudah jalan, proses kedua gagal memakai port yang sama dan langsung berhenti
    subprocess.Popen([str(pythonw), str(aplikasi)], cwd=AKAR,
                     creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP)
    print(f"Terpasang: {PEMICU}")
    print("Dasbor: http://127.0.0.1:8501")


if __name__ == "__main__":
    main()
