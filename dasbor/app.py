"""Dasbor yang membaca harga.sqlite setiap halaman dimuat. Hanya pustaka bawaan Python.

python dasbor/app.py   lalu buka http://127.0.0.1:8501
"""
import argparse
import sqlite3
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

AKAR = Path(__file__).resolve().parent.parent
DB = AKAR / "harga.sqlite"

CSS = """
:root{color-scheme:light;--page:#f4f4f2;--card:#fcfcfb;--text:#0b0b0b;--text2:#52514e;--grid:#e4e3df;--s1:#2a78d6;--s2:#eb6834}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--page:#111110;--card:#1a1a19;--text:#f0efec;--text2:#c3c2b7;--grid:#2e2e2b;--s1:#3987e5;--s2:#d95926}}
body{margin:0;background:var(--page);color:var(--text);font:15px/1.5 system-ui,"Segoe UI",sans-serif}
main{max-width:1000px;margin:0 auto;padding:20px 16px 48px}
section{background:var(--card);border:1px solid var(--grid);border-radius:12px;padding:16px;margin-top:16px}
h1{margin:0;font-size:1.45rem}h2{margin:0 0 6px;font-size:1.05rem}p{margin:6px 0;color:var(--text2)}
nav a{color:var(--s1);margin-right:14px}select,button{font:inherit;padding:6px 10px;margin-right:8px}
.scroll{overflow:auto;max-height:340px}table{width:100%;border-collapse:collapse;font-size:.86rem}
th,td{padding:5px 8px;border-bottom:1px solid var(--grid);text-align:right;white-space:nowrap}
th:first-child,td:first-child{text-align:left}
svg{width:100%;height:auto}svg text{fill:var(--text2);font-size:12px}
.legend span{margin-right:16px;font-size:.85rem;color:var(--text2)}.legend i{display:inline-block;width:16px;height:3px;margin-right:6px;vertical-align:middle}
.src{font-size:.78rem}
"""


def rp(x):
    return "–" if x is None else "Rp" + f"{x:,.0f}".replace(",", ".")


def angka(x, d=1):
    return "–" if x is None else f"{x:.{d}f}".replace(".", ",")


def tabel(judul, baris):
    if not baris:
        return "<p>Tidak ada data.</p>"
    kepala = "".join(f"<th>{escape(j)}</th>" for j in judul)
    isi = "".join("<tr>" + "".join(f"<td>{escape(str(x))}</td>" for x in r) + "</tr>" for r in baris)
    return f'<div class="scroll"><table><tr>{kepala}</tr>{isi}</table></div>'


def grafik(label, deret):
    """deret: daftar (nama, warna, nilai). Sumbu tegak tidak dimulai dari nol."""
    semua = [v for _, _, nilai in deret for v in nilai]
    if len(label) < 2:
        return "<p>Data belum cukup untuk grafik.</p>"
    lo, hi = min(semua), max(semua)
    jeda = (hi - lo) * 0.08 or 100
    lo, hi = lo - jeda, hi + jeda
    X = lambda i: 70 + i * 890 / (len(label) - 1)
    Y = lambda v: 10 + (hi - v) * 230 / (hi - lo)
    s = ['<svg viewBox="0 0 975 270" role="img" aria-label="Grafik garis harga per minggu">']
    for k in range(5):
        v = lo + (hi - lo) * k / 4
        s.append(f'<line x1="70" x2="960" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="var(--grid)"/>'
                 f'<text x="62" y="{Y(v) + 4:.1f}" text-anchor="end">{v:,.0f}</text>'.replace(",", "."))
    for i in range(0, len(label), max(1, len(label) // 6)):
        s.append(f'<text x="{X(i):.1f}" y="262" text-anchor="middle">{escape(label[i])}</text>')
    for nama, warna, nilai in deret:
        titik = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(nilai))
        s.append(f'<polyline fill="none" stroke="{warna}" stroke-width="2" points="{titik}"/>')
        for i, v in enumerate(nilai):
            s.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="6" fill="transparent">'
                     f'<title>{escape(label[i])} {escape(nama)}: {rp(v)}</title></circle>')
    s.append("</svg>")
    legenda = "".join(f'<span><i style="background:{w}"></i>{escape(n)}</span>' for n, w, _ in deret)
    return f'<div class="legend">{legenda}</div>' + "".join(s)


def halaman(con, daerah, bahan):
    daftar_d = con.execute("SELECT kode_daerah, nama FROM daerah ORDER BY nama").fetchall()
    daftar_b = con.execute("SELECT kode_komoditas, nama FROM komoditas ORDER BY nama").fetchall()
    nama_d, nama_b = dict(daftar_d), dict(daftar_b)
    d = daerah if daerah in nama_d else next(k for k, n in daftar_d if n == "Kota Semarang")
    b = bahan if bahan in nama_b else "com_14"

    def pilihan(daftar, aktif):
        return "".join(f'<option value="{k}"{" selected" if k == aktif else ""}>{escape(n)}</option>' for k, n in daftar)

    # 1. Deskriptif
    mingguan = con.execute("""SELECT awal_minggu, rata, terendah, tertinggi, jumlah_hari FROM harga_mingguan
        WHERE kode_daerah = ? AND kode_komoditas = ? ORDER BY awal_minggu""", (d, b)).fetchall()
    semua = dict(con.execute("""SELECT awal_minggu, AVG(rata) FROM harga_mingguan
        WHERE kode_komoditas = ? GROUP BY awal_minggu""", (b,)).fetchall())
    terakhir = mingguan[-1][0]
    banding = con.execute("""SELECT d.nama, m.rata FROM harga_mingguan m JOIN daerah d USING (kode_daerah)
        WHERE m.kode_komoditas = ? AND m.awal_minggu = ? ORDER BY m.rata DESC""", (b, terakhir)).fetchall()

    # 2. Diagnostik
    lonjak = con.execute("""SELECT a.awal_minggu, a.rata, a.perubahan_persen,
          (SELECT COUNT(*) FROM harga_mingguan x WHERE x.awal_minggu = a.awal_minggu
             AND x.kode_komoditas = a.kode_komoditas AND x.kode_daerah <> a.kode_daerah AND x.perubahan_persen > 10),
          (SELECT group_concat(DISTINCT l.nama) FROM hari_libur l JOIN kalender k USING (tanggal)
             WHERE k.awal_minggu IN (a.awal_minggu, date(a.awal_minggu, '+7 days')))
        FROM harga_mingguan a WHERE a.kode_daerah = ? AND a.kode_komoditas = ? AND a.perubahan_persen > 10
        ORDER BY a.awal_minggu DESC""", (d, b)).fetchall()
    sql_g1 = (AKAR / "sql" / "diagnostik" / "G1-menjelang-libur.sql").read_text(encoding="utf-8").strip().rstrip(";")
    g1 = [r for r in con.execute(sql_g1) if r[0] == nama_b[b]]
    sql_g2 = (AKAR / "sql" / "diagnostik" / "G2-naik-serentak.sql").read_text(encoding="utf-8").strip().rstrip(";")
    g2 = [r for r in con.execute(sql_g2) if r[0] == nama_b[b]]

    # 3. Prediktif
    depan = con.execute("""SELECT awal_minggu, harga_terakhir, prediksi, batas_bawah, batas_atas, metode
        FROM prediksi_depan WHERE kode_daerah = ? AND kode_komoditas = ?""", (d, b)).fetchone()
    ev = con.execute("""SELECT jumlah_minggu, mae_baseline, mae_model FROM evaluasi
        WHERE kode_daerah = ? AND kode_komoditas = ?""", (d, b)).fetchone()
    uji = con.execute("""SELECT awal_minggu, aktual, baseline, model FROM prediksi_uji
        WHERE kode_daerah = ? AND kode_komoditas = ? ORDER BY awal_minggu""", (d, b)).fetchall()

    # 4. Preskriptif
    saran = con.execute("""SELECT k.nama, s.perubahan_persen, s.beli_awal_kg, s.beli_tunda_kg, s.dikurangi_kg,
          s.beli_awal_kg * s.harga_awal + s.beli_tunda_kg * s.harga_tunda, s.total_daerah, s.anggaran
        FROM saran s JOIN komoditas k USING (kode_komoditas) WHERE s.kode_daerah = ? ORDER BY k.nama""", (d,)).fetchall()
    sim = con.execute("SELECT strategi, total_biaya FROM simulasi WHERE kode_daerah = ? ORDER BY total_biaya", (d,)).fetchall()

    ulang = con.execute("""SELECT awal_minggu, mae_model, mae_baseline, koefisien_dilatih_sampai, catatan
        FROM evaluasi_ulang WHERE kode_komoditas = ? ORDER BY awal_minggu DESC""", (b,)).fetchall()
    data_sampai = con.execute("SELECT MAX(tanggal) FROM harga").fetchone()[0]
    berkas_log = AKAR / "log" / "pembaruan.md"
    catatan = []
    if berkas_log.exists():
        catatan = [[s.strip() for s in x.strip().strip("|").split("|")]
                   for x in berkas_log.read_text(encoding="utf-8").splitlines() if x.startswith("| 20")]

    D, B = escape(nama_d[d]), escape(nama_b[b])
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Belanja Warung Jawa Tengah</title>
<style>{CSS}</style></head><body><main>
<h1>Belanja Warung Jawa Tengah</h1>
<p>{B}, {D}. Harga rata-rata mingguan, rupiah per kg. Data sampai {data_sampai}.</p>
<form method="get"><select name="daerah" aria-label="Daerah">{pilihan(daftar_d, d)}</select><select name="bahan" aria-label="Bahan">{pilihan(daftar_b, b)}</select><button>Tampilkan</button></form>
<nav><a href="#apa">Apa yang terjadi</a><a href="#mengapa">Mengapa</a><a href="#depan">Minggu depan</a><a href="#saran">Saran belanja</a><a href="#sistem">Pembaruan</a></nav>

<section id="apa"><h2>Apa yang terjadi: berapa harga per minggu, dan bagaimana dibanding daerah lain?</h2>
{grafik([r[0] for r in mingguan], [(nama_d[d], "var(--s1)", [r[1] for r in mingguan]), ("Rata-rata 12 daerah", "var(--s2)", [semua[r[0]] for r in mingguan])])}
{tabel(["Awal minggu", "Rata-rata", "Terendah", "Tertinggi", "Hari"], [(r[0], rp(r[1]), rp(r[2]), rp(r[3]), r[4]) for r in reversed(mingguan[-12:])])}
<p>Minggu {terakhir} di semua daerah:</p>{tabel(["Daerah", "Rata-rata"], [(n, rp(v)) for n, v in banding])}
<p class="src">Sumber: view harga_mingguan di harga.sqlite.</p></section>

<section id="mengapa"><h2>Mengapa: kapan harga naik lebih dari 10%, dan apa yang menyertainya?</h2>
{tabel(["Awal minggu", "Rata-rata", "Kenaikan", "Daerah lain ikut naik", "Libur minggu itu atau berikutnya"], [(r[0], rp(r[1]), angka(r[2]) + "%", f"{r[3]} dari {len(daftar_d) - 1}", r[4] or "tidak ada") for r in lonjak])}
<p>Seberapa sering naik di atas 10% (semua daerah):</p>
{tabel(["Kelompok minggu", "Persen naik di atas 10%"], [(r[1], angka(r[5], 2) + "%") for r in g1])}
<p>Persen daerah lain yang ikut naik:</p>{tabel(["Kondisi daerah acuan", "Persen daerah lain naik"], [(r[1], angka(r[3], 2) + "%") for r in g2])}
<p>Angka ini menunjukkan kejadian yang bersamaan, bukan bukti sebab.</p>
<p class="src">Sumber: sql/diagnostik/G1-menjelang-libur.sql dan G2-naik-serentak.sql, dijalankan pada harga.sqlite.</p></section>

<section id="depan"><h2>Minggu depan: berapa kisaran harganya?</h2>
<p><b>Minggu {depan[0]}: {rp(depan[2])}</b> (kisaran {rp(depan[3])} sampai {rp(depan[4])}). Minggu terakhir {rp(depan[1])}. Metode: {escape(depan[5])}.</p>
<p>Uji {ev[0]} minggu di {D}: MAE pembanding {rp(ev[1])}, MAE model {rp(ev[2])}. Makin kecil makin baik. Kisaran belum diuji cakupannya.</p>
{grafik([r[0] for r in uji], [("Kenyataan", "var(--s1)", [r[1] for r in uji]), ("Prediksi model", "var(--s2)", [r[3] for r in uji])])}
{tabel(["Awal minggu", "Kenyataan", "Pembanding", "Model"], [(r[0], rp(r[1]), rp(r[2]), rp(r[3])) for r in reversed(uji)])}
<p class="src">Sumber: tabel prediksi_depan, evaluasi, prediksi_uji (dibuat model/latih.py).</p></section>

<section id="saran"><h2>Saran belanja: berapa kg dibeli di awal minggu dan berapa ditunda?</h2>
<p>Untuk semua bahan di {D}, minggu {depan[0]}. <b>Perkiraan {rp(saran[0][6])}</b> dari anggaran {rp(saran[0][7])}. Kebutuhan, lama simpan, dan anggaran adalah asumsi simulasi.</p>
{tabel(["Bahan", "Prediksi perubahan", "Beli awal", "Beli pertengahan", "Dikurangi", "Perkiraan biaya"], [(r[0], angka(r[1]) + "%", angka(r[2], 2) + " kg", angka(r[3], 2) + " kg", angka(r[4], 2) + " kg", rp(r[5])) for r in saran])}
<p>Simulasi biaya pada 20 minggu uji:</p>{tabel(["Strategi", "Total biaya"], [(s.replace("_", " "), rp(v)) for s, v in sim])}
<p>Selisih antar-strategi sangat kecil; jangan dibaca sebagai penghematan yang pasti.</p>
<p class="src">Sumber: tabel saran dan simulasi (dibuat preskriptif/saran_belanja.py).</p></section>
<section id="sistem"><h2>Pembaruan: apakah data baru dan model masih bisa dipercaya?</h2>
<p>Penilaian ulang model {B} pada minggu yang baru masuk (semua daerah). Bila model kalah dua minggu berturut-turut, model dilatih ulang.</p>
{tabel(["Minggu", "MAE model", "MAE pembanding", "Koefisien dilatih sampai", "Catatan"], [(r[0], rp(r[1]), rp(r[2]), r[3], r[4] or "-") for r in ulang]) if ulang else "<p>Belum ada minggu baru yang lengkap untuk dinilai.</p>"}
<p>Log pembaruan terakhir:</p>
{tabel(["Waktu (WIB)", "Baris baru", "Direvisi", "Ganda", "Kosong", "MAE", "Status"], list(reversed(catatan))[:8])}
<p class="src">Sumber: tabel evaluasi_ulang dan log/pembaruan.md.</p></section>
<p class="src">Data: PIHPS Nasional, Bank Indonesia. Hanya 12 kabupaten/kota Jawa Tengah.</p>
</main></body></html>"""


class Penangan(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/":
            self.send_error(404)
            return
        q = parse_qs(url.query)
        try:
            daerah = int(q.get("daerah", ["0"])[0])
        except ValueError:
            daerah = 0
        try:
            con = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
            try:
                isi, kode = halaman(con, daerah, q.get("bahan", [""])[0]), 200
            finally:
                con.close()
        except (sqlite3.Error, TypeError, IndexError):
            isi, kode = "<meta charset=utf-8><p>Database belum lengkap. Jalankan: python etl/bangun.py</p>", 503
        data = isi.encode("utf-8")
        self.send_response(kode)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8501)
    port = ap.parse_args().port
    if not DB.exists():
        raise SystemExit("harga.sqlite belum ada. Jalankan dulu: python etl/muat.py")
    print(f"Dasbor: http://127.0.0.1:{port}  (Ctrl+C untuk berhenti)")
    ThreadingHTTPServer(("127.0.0.1", port), Penangan).serve_forever()
