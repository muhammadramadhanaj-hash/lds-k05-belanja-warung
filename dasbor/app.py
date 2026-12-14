"""Dasbor yang membaca harga.sqlite setiap halaman dimuat. Hanya pustaka bawaan Python.

python dasbor/app.py            lalu buka http://127.0.0.1:8501
python dasbor/app.py --ekspor   tulis dasbor.html yang bisa dibuka langsung tanpa server
"""
import argparse
import os
import sqlite3
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from data import AKAR, DB, halaman

if sys.stderr is None:  # dijalankan tersembunyi dengan pythonw: tidak ada jendela untuk catatan
    sys.stdout = sys.stderr = open(os.devnull, "w")


class Penangan(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] != "/":
            self.send_error(404)
            return
        try:
            isi, kode = halaman(), 200
        except (sqlite3.Error, TypeError, IndexError):
            isi, kode = "<meta charset=utf-8><p>Database belum lengkap. Jalankan: python etl/bangun.py</p>", 503
        data = isi.encode("utf-8")
        self.send_response(kode)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8501)
    ap.add_argument("--ekspor", action="store_true", help="tulis dasbor.html lalu selesai")
    arg = ap.parse_args()
    if not DB.exists():
        raise SystemExit("harga.sqlite belum ada. Jalankan dulu: python etl/bangun.py")
    if arg.ekspor:
        (AKAR / "dasbor.html").write_text(halaman(), encoding="utf-8")
        print(f"Ditulis: {AKAR / 'dasbor.html'}")
    else:
        print(f"Dasbor: http://127.0.0.1:{arg.port}  (Ctrl+C untuk berhenti)")
        ThreadingHTTPServer(("127.0.0.1", arg.port), Penangan).serve_forever()
