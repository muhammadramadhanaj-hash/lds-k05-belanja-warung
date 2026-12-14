"""Menyusun laporan.pdf dan slide.pdf dari harga.sqlite, log, dan hasil evaluasi.

python etl/bangun.py
python laporan/buat_laporan.py
"""
import csv
import sqlite3
from datetime import date
from pathlib import Path

from reportlab.graphics.charts.linecharts import HorizontalLineChart
from reportlab.graphics.shapes import Drawing, String
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Frame, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

AKAR = Path(__file__).resolve().parent.parent
BIRU = colors.HexColor("#14315c")
ORANYE = colors.HexColor("#c2571a")
GARIS = colors.HexColor("#d5d5d0")
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
BAHAN = {"com_16": "Cabai rawit merah", "com_14": "Cabai merah keriting", "com_11": "Bawang merah",
         "com_12": "Bawang putih", "com_10": "Telur ayam"}
# perkiraan pada memo 4 Desember (commit 4323208), untuk minggu 7-11 Desember, Kota Semarang
MEMO_LAMA = {"com_14": (56497, 48330, 66760), "com_16": (62443, 53658, 74394), "com_11": (31241, 29312, 33399),
             "com_12": (36500, 35438, 37340), "com_10": (26250, 25387, 27172)}

# contoh resep pada dasbor (sama dengan RESEP_AWAL di dasbor/templat.html): nama, harga jual, biaya lain, porsi, gram
RESEP = [("Nasi sambal telur", 12000, 4500, 40, {"com_16": 8, "com_14": 8, "com_11": 8, "com_12": 4, "com_10": 60}),
         ("Ayam geprek (sambalnya)", 15000, 8500, 50, {"com_16": 15, "com_12": 5}),
         ("Telur balado", 10000, 3500, 30, {"com_16": 4, "com_14": 12, "com_11": 8, "com_12": 3, "com_10": 60})]


def tgl(s):
    d = date.fromisoformat(s)
    return f"{d.day} {BULAN[d.month - 1]} {d.year}"


def rp(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")


def ribu(x):
    return f"{x:,.0f}".replace(",", ".")


def koma(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def gaya(nama, ukuran, **kw):
    kw.setdefault("leading", ukuran * 1.38)
    kw.setdefault("fontName", "Helvetica")
    return ParagraphStyle(nama, fontSize=ukuran, **kw)


ISI = gaya("isi", 10, spaceAfter=6)
H1 = gaya("h1", 18, fontName="Helvetica-Bold", textColor=BIRU, spaceAfter=8)
H2 = gaya("h2", 12.5, fontName="Helvetica-Bold", textColor=BIRU, spaceBefore=10, spaceAfter=6, keepWithNext=1)
KECIL = gaya("kecil", 8, textColor=colors.HexColor("#666666"), spaceAfter=6)


def tabel(baris, lebar, ukuran=8.8):
    sel = gaya("sel", ukuran)
    kepala = gaya("kepala", ukuran, fontName="Helvetica-Bold", textColor=colors.white)
    data = [[Paragraph(str(x), kepala if i == 0 else sel) for x in r] for i, r in enumerate(baris)]
    t = Table(data, colWidths=lebar, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), BIRU), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LINEBELOW", (0, 1), (-1, -1), 0.5, GARIS)]))
    return t


def grafik(label, deret, lebar, tinggi, ukuran=8):
    g = Drawing(lebar, tinggi)
    c = HorizontalLineChart()
    c.x, c.y, c.width, c.height = 46, 24, lebar - 56, tinggi - 44
    c.data = [nilai for _, _, nilai in deret]
    c.categoryAxis.categoryNames = [x if i % max(1, len(label) // 6) == 0 else "" for i, x in enumerate(label)]
    c.categoryAxis.labels.fontSize = ukuran
    c.valueAxis.labels.fontSize = ukuran
    c.valueAxis.labelTextFormat = ribu
    c.valueAxis.visibleGrid = True
    c.valueAxis.gridStrokeColor = GARIS
    c.valueAxis.forceZero = False
    x = 46
    for i, (nama, warna, _) in enumerate(deret):
        c.lines[i].strokeColor = warna
        c.lines[i].strokeWidth = 1.6
        g.add(String(x, tinggi - 10, nama, fontSize=ukuran + 1, fillColor=warna, fontName="Helvetica-Bold"))
        x += len(nama) * (ukuran + 1) * 0.6 + 24
    g.add(c)
    return g


def muat():
    con = sqlite3.connect(f"file:{(AKAR / 'harga.sqlite').as_posix()}?mode=ro", uri=True)
    q = lambda sql, *a: con.execute(sql, a).fetchall()
    berkas = lambda p: q((AKAR / p).read_text(encoding="utf-8").strip().rstrip(";"))
    d = q("SELECT kode_daerah FROM daerah WHERE nama = 'Kota Semarang'")[0][0]
    x = {}
    x["sampai"], x["mulai"], x["baris"] = q("SELECT MAX(tanggal), MIN(tanggal), COUNT(*) FROM harga")[0]
    x["janggal"] = q("SELECT COUNT(*) FROM harga WHERE janggal = 1")[0][0]
    x["mingguan"] = {k: q("SELECT awal_minggu, rata FROM harga_mingguan WHERE kode_daerah = ? AND kode_komoditas = ? "
                          "ORDER BY awal_minggu", d, k) for k in BAHAN}
    x["d3"] = berkas("sql/deskriptif/D3-ringkasan-bahan.sql")
    x["g1"] = berkas("sql/diagnostik/G1-menjelang-libur.sql")
    x["g2"] = berkas("sql/diagnostik/G2-naik-serentak.sql")
    x["uji"] = {r[0]: (r[1], r[2]) for r in q("SELECT kode_komoditas, mae_baseline, mae_model FROM evaluasi WHERE kode_daerah IS NULL")}
    x["ulang"] = q("SELECT awal_minggu, kode_komoditas, mae_model, mae_baseline, catatan FROM evaluasi_ulang ORDER BY 1, 2")
    x["depan"] = {r[0]: r[1:] for r in q("SELECT kode_komoditas, awal_minggu, prediksi, batas_bawah, batas_atas, metode "
                                         "FROM prediksi_depan WHERE kode_daerah = ?", d)}
    x["saran"] = {r[0]: r[1:] for r in q("SELECT kode_komoditas, beli_awal_kg, beli_tunda_kg, "
                                         "beli_awal_kg * harga_awal + beli_tunda_kg * harga_tunda, total_daerah, anggaran "
                                         "FROM saran WHERE kode_daerah = ?", d)}
    x["potong"] = [f"{BAHAN[r[0]].lower()} {r[1]:g} kg".replace(".", ",") for r in q(
        "SELECT kode_komoditas, dikurangi_kg FROM saran WHERE kode_daerah = ? AND dikurangi_kg > 0", d)]
    x["rapor"] = {}
    for k in BAHAN:
        kolom = "model" if x["depan"][k][4] == "model" else "baseline"
        selisih = [abs(t / a - 1) for a, t in q(f"SELECT aktual, {kolom} FROM prediksi_uji "
                                                 "WHERE kode_daerah = ? AND kode_komoditas = ?", d, k)]
        x["rapor"][k] = (sum(v <= .05 for v in selisih), sum(v <= .10 for v in selisih), len(selisih))
    con.close()
    log = (AKAR / "log" / "pembaruan.md").read_text(encoding="utf-8").splitlines()
    x["log"] = [[s.strip() for s in b.strip().strip("|").split("|")] for b in log if b.startswith("| 20")]
    anggota = (AKAR / "00-admin" / "anggota.md").read_text(encoding="utf-8").splitlines()
    x["anggota"] = [[s.strip() for s in b.strip().strip("|").split("|")][:2] for b in anggota
                    if b.startswith("| ") and not b.startswith("| Nama")]
    return x


def isi_tabel(x):
    """Tabel yang dipakai laporan dan slide: daftar baris, baris pertama kepala."""
    t = {}
    t["d3"] = [["Bahan", "Rata-rata", "Terendah", "Tertinggi", "Perubahan mingguan"]] + [
        [r[0], rp(r[1]), rp(r[2]), rp(r[3]), koma(r[4]) + "%"] for r in x["d3"]]
    nama = list(dict.fromkeys(r[0] for r in x["g1"]))
    g1 = {(r[0], r[1]): r[5] for r in x["g1"]}
    g2 = {(r[0], r[1]): r[3] for r in x["g2"]}
    t["diag"] = [["Bahan", "Naik >10% dekat libur", "Naik >10% minggu lain",
                  "Daerah lain ikut, saat acuan naik", "Saat acuan tidak naik"]] + [
        [n, koma(g1[n, "Menjelang atau saat libur"]) + "%", koma(g1[n, "Minggu lain"]) + "%",
         koma(g2[n, "Daerah acuan naik >10%"]) + "%", koma(g2[n, "Daerah acuan tidak naik >10%"]) + "%"] for n in nama]
    t["uji"] = [["Bahan", "MAE pembanding", "MAE model", "Lebih baik"]] + [
        [BAHAN[k], rp(x["uji"][k][0]), rp(x["uji"][k][1]), "model" if x["uji"][k][1] < x["uji"][k][0] else "pembanding"]
        for k in BAHAN]
    t["ulang"] = [["Minggu", "Bahan", "MAE model", "MAE pembanding", "Catatan"]] + [
        [tgl(r[0]), BAHAN[r[1]], rp(r[2]), rp(r[3]), r[4] or "-"] for r in x["ulang"]]
    t["depan"] = [["Bahan", "Perkiraan", "Kisaran", "Cara"]] + [
        [BAHAN[k], rp(x["depan"][k][1]), f"{rp(x['depan'][k][2])} sampai {rp(x['depan'][k][3])}",
         "model" if x["depan"][k][4] == "model" else "harga minggu ini"] for k in BAHAN]
    t["saran"] = [["Bahan", "Awal minggu", "Tengah minggu", "Perkiraan biaya"]] + [
        [BAHAN[k], koma(x["saran"][k][0]) + " kg", koma(x["saran"][k][1]) + " kg", rp(x["saran"][k][2])] for k in BAHAN]
    t["potong"] = (f"Agar muat di anggaran, jumlahnya sudah dikurangi dari kebutuhan seminggu: {', '.join(x['potong'])}."
                   if x["potong"] else "Seluruh kebutuhan seminggu masih muat di anggaran.")
    t["total"], t["anggaran"] = x["saran"]["com_16"][3], x["saran"]["com_16"][4]
    nyata = {k: dict(x["mingguan"][k])["2026-12-07"] for k in BAHAN}
    t["cek"] = [["Bahan", "Perkiraan", "Kisaran", "Kenyataan", "Dalam kisaran"]] + [
        [BAHAN[k], rp(p), f"{rp(lo)} sampai {rp(hi)}", rp(nyata[k]), "ya" if lo <= nyata[k] <= hi else "tidak"]
        for k, (p, lo, hi) in MEMO_LAMA.items()]
    t["rapor"] = [["Bahan", "Meleset paling banyak 5%", "Meleset paling banyak 10%", "Nilai"]] + [
        [BAHAN[k], f"{a} dari {n} minggu", f"{b} dari {n} minggu",
         "Bisa diandalkan" if a >= .8 * n else "Cukup" if a >= .5 * n else "Hati-hati"]
        for k, (a, b, n) in x["rapor"].items()]
    t["porsi"] = [["Menu (contoh)", "Modal lima bahan", "Minggu depan", "Harga jual", "Sisa untung per porsi"]]
    for nama, jual, lain, _, gram in RESEP:
        kini = sum(g / 1000 * x["mingguan"][k][-1][1] for k, g in gram.items())
        depan = sum(g / 1000 * x["depan"][k][1] for k, g in gram.items())
        t["porsi"].append([nama, rp(kini), f"{'+' if depan >= kini else '-'}{rp(abs(depan - kini))}", rp(jual),
                           rp(jual - lain - kini)])
    t["log"] = [["Waktu (WIB)", "Baris baru", "Direvisi", "Ganda", "Kosong", "MAE model / pembanding", "Status"]] + x["log"]
    return t


ALTERNATIF = [
    "Hanya ingin tahu harga hari ini: PIHPS sudah cukup.",
    "Hanya membeli bawang atau telur: harganya jarang berubah besar.",
    "Tujuan utama menekan biaya: penghematan belum terbukti.",
    "Pemakaian sangat sedikit, atau bahan tidak bisa disimpan.",
    "Perlu mencatat penjualan dan stok: pakai aplikasi kasir.",
    "Daerah di luar 12 kabupaten/kota PIHPS.",
]


def laporan(x, t):
    P = lambda s, g=ISI: Paragraph(s, g)
    L = 17 * cm
    label = [tgl(a)[:-5] for a, _ in x["mingguan"]["com_14"]][-30:]
    deret = lambda k: [v for _, v in x["mingguan"][k]][-30:]
    c = [
        P("Sistem Database Belanja Bahan Warung Makan Jawa Tengah", H1),
        P("Laporan Tugas Besar Lab Sains Data, Kelompok 5<br/>Program Studi Bisnis Digital, FEB UNDIP"),
        tabel([["Nama", "NIM"]] + x["anggota"], [10 * cm, 7 * cm]),
        P("1. Ringkasan", H2),
        P(f"Sistem ini membantu pemilik warung makan memutuskan berapa kilogram cabai, bawang, dan telur yang dibeli di awal "
          f"minggu. Datanya {ribu(x['baris'])} harga harian PIHPS untuk 12 kabupaten/kota, {tgl(x['mulai'])} sampai "
          f"{tgl(x['sampai'])}. Empat jenis analitik tersaji di dasbor, data diperbarui terjadwal tiap Senin, dan "
          "keluarannya menjadi memo satu halaman. Model tidak selalu lebih baik daripada pembanding sederhana, dan "
          "penghematan dari aturan belanja belum terbukti."),
        P("2. Pengguna dan keputusan", H2),
        P("Pemilik warung makan memutuskan, setiap Minggu sore, jumlah cabai rawit merah, cabai merah keriting, bawang "
          "merah, bawang putih, dan telur ayam yang dibeli di awal minggu; sisanya dibeli bertahap. Profil warung adalah "
          "<b>asumsi simulasi, bukan hasil wawancara</b>: kebutuhan 3 kg, 2 kg, 3 kg, 1,5 kg, dan 10 kg per minggu; lama "
          f"simpan 3, 3, 14, 14, dan 7 hari; anggaran {rp(t['anggaran'])} per minggu."),
        P("3. Data dan database", H2),
        P("Sumber: PIHPS Nasional, Bank Indonesia (bi.go.id/hargapangan). Izin pemakaian ulang tidak ditemukan di situsnya. "
          "Hari libur disalin ke data/sumber/hari_libur.csv. Database SQLite berisi tabel daerah, komoditas, kalender, "
          "hari_libur, dan harga, ditambah view harga_analisis dan harga_mingguan (skema/erd.md). "
          f"Baris yang ditandai janggal (lonjakan sehari yang tidak bertahan): {x['janggal']}; baris itu disimpan tetapi "
          "tidak dipakai analisis. Rincian pemeriksaan awal ada di laporan-mutu-data.md."),
        P("4. Pembaruan terjadwal dan cek mutu", H2),
        P("etl/perbarui.py mengambil data, memeriksa mutu, memuat, menilai ulang model, menyusun saran, dan menulis satu "
          "baris log. Data tidak dimuat bila ada baris ganda, harga di luar Rp5.000 sampai Rp300.000, sel kosong di atas 5%, "
          "atau satu daerah tanpa data. GitHub Actions menjalankannya tiap Senin 06.00 WIB. Jalan terjadwal terbukti dua kali: "
          "7 Desember (terlambat sekitar 5 jam) dan 14 Desember (terlambat sekitar 11,5 jam); jalan lain pada log ini dipicu manual."),
        tabel(t["log"], [2.8 * cm, 1.4 * cm, 1.4 * cm, 1.1 * cm, 1.3 * cm, 3.6 * cm, 5.4 * cm], 7.5),
        P("5. Deskriptif: apa yang terjadi", H2),
        grafik(label, [("Cabai rawit merah", BIRU, deret("com_16")), ("Cabai merah keriting", ORANYE, deret("com_14"))], L, 190),
        P("Rata-rata mingguan Kota Semarang, Rp per kg, 30 minggu terakhir.", KECIL),
        tabel(t["d3"], [5.4 * cm, 2.8 * cm, 2.6 * cm, 2.6 * cm, 3.6 * cm]),
        P("12 daerah, seluruh periode (query D3). Cabai paling bergejolak, sehingga waktu beli paling berarti untuk cabai.", KECIL),
        P("6. Diagnostik: apa yang menyertai kenaikan", H2),
        tabel(t["diag"], [5 * cm, 3 * cm, 3 * cm, 3.2 * cm, 2.8 * cm]),
        P("Query G1 dan G2. Kenaikan cabai cenderung terjadi serentak di banyak daerah. Dugaan bahwa kenaikan lebih sering "
          "menjelang libur tidak didukung untuk cabai dan bawang merah. Angka ini kejadian bersamaan, bukan bukti sebab."),
        P("7. Prediktif: minggu depan", H2),
        P("Regresi linear atas perubahan log harga, satu model per bahan. Pembanding: harga minggu depan sama dengan minggu "
          "ini. Uji 20 minggu (6 Juli sampai 16 November 2026), rata-rata 12 daerah:"),
        tabel(t["uji"], [6 * cm, 4 * cm, 4 * cm, 3 * cm]),
        P("Evaluasi ulang pada minggu baru. Model satu bahan dilatih ulang bila kalah dua minggu berturut-turut.", ISI),
        tabel(t["ulang"], [2.6 * cm, 3.8 * cm, 2.4 * cm, 2.8 * cm, 5.4 * cm], 8),
        P(f"Perkiraan Kota Semarang untuk minggu mulai {tgl(x['depan']['com_14'][0])}:"),
        tabel(t["depan"], [4.6 * cm, 3 * cm, 5.8 * cm, 3.6 * cm]),
        KeepTogether([
            P("<b>Rapor perkiraan</b> (Kota Semarang, 20 minggu uji, cara yang sekarang dipakai tiap bahan):"),
            tabel(t["rapor"], [4.8 * cm, 4.4 * cm, 4.4 * cm, 3.4 * cm])]),
        P("Nilai \"Bisa diandalkan\" bila minimal 80% minggu meleset paling banyak 5%, \"Hati-hati\" bila kurang dari 50%. "
          "Untuk cabai, pemilik warung sebaiknya membaca kisaran, bukan satu angka."),
        P("8. Preskriptif: saran belanja", H2),
        P("Bila perkiraan naik lebih dari 2%, beli di awal sebanyak yang tahan disimpan; selain itu cukup untuk dua hari. "
          "Jumlah dibulatkan ke 0,25 kg dan dipotong bila melebihi anggaran."),
        tabel(t["saran"], [6 * cm, 3.5 * cm, 3.5 * cm, 4 * cm]),
        P(f"Total {rp(t['total'])} dari anggaran {rp(t['anggaran'])}. Pada simulasi 20 minggu, aturan ini hanya 0,02% lebih "
          "murah daripada belanja bertahap; selisih itu tidak cukup untuk menyatakan ada penghematan."),
        P(t["potong"]),
        KeepTogether([
            P("<b>Modal per porsi.</b> Dasbor mengubah resep menjadi modal per porsi dan daftar belanja seminggu. Resep, "
              "harga jual, dan biaya lain di bawah adalah <b>contoh buatan, bukan data warung</b>."),
            tabel(t["porsi"], [5 * cm, 3.2 * cm, 2.8 * cm, 2.6 * cm, 3.4 * cm])]),
        P("Hanya lima bahan yang dihitung dari data; beras, minyak, gas, dan lainnya dimasukkan sebagai biaya lain."),
        KeepTogether([
            P("9. Memo keputusan diuji kenyataan", H2),
            P("Memo minggu 7 sampai 11 Desember (data sampai 3 Desember) dibandingkan dengan rata-rata harga Kota Semarang "
              "pada minggu itu:"),
            tabel(t["cek"], [4.2 * cm, 2.4 * cm, 5.4 * cm, 2.6 * cm, 2.4 * cm])]),
        P("Untuk cabai, perkiraan tunggal meleset lebih dari Rp9.000 per kg. Kisaran lebih berguna daripada satu angka. "
          "Memo terbaru: memo-keputusan.pdf."),
        P("10. Kapan alternatif lebih baik", H2),
    ]
    c += [P("• " + s) for s in ALTERNATIF]
    c += [
        P("Perbandingan biaya dan fitur ada di KENAPA-KAMI.md.", KECIL),
        P("11. Keterbatasan", H2),
        P("Profil warung belum diuji ke pemilik warung. Harga PIHPS adalah rata-rata pasar tradisional, bukan harga pedagang "
          "langganan. Masa pembaruan baru 12 hari dan baru dua minggu yang dinilai ulang. Cakupan kisaran perkiraan belum "
          "diuji. README belum diuji orang di luar kelompok."),
        P("12. Penggunaan AI dan kontribusi", H2),
        P("Sebagian besar kode, query, dan dokumen disusun dengan Claude Code dan di-commit dari satu akun anggota. "
          "Perintah dan hasil tiap pekerjaan dicatat di LOG-AI.md. Pemeriksaan oleh anggota yang belum dilakukan dibiarkan "
          "kosong di sana."),
    ]
    dok = SimpleDocTemplate(str(AKAR / "laporan.pdf"), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.8 * cm, bottomMargin=1.8 * cm, title="Laporan Tugas Besar Kelompok 5",
                            author="Kelompok 5")

    def nomor(kanvas, dok_):
        kanvas.setFont("Helvetica", 8)
        kanvas.drawRightString(A4[0] - 2 * cm, 1 * cm, str(dok_.page))

    dok.build(c, onFirstPage=nomor, onLaterPages=nomor)
    return dok.page


def slide(x, t):
    W, H = 960, 540
    kanvas = Canvas(str(AKAR / "slide.pdf"), pagesize=(W, H))
    kanvas.setTitle("Slide Tugas Besar Kelompok 5")
    kanvas.setAuthor("Kelompok 5")
    B = gaya("b", 17, spaceAfter=10)
    S = gaya("s", 11, textColor=colors.HexColor("#666666"))
    P = lambda s, g=B: Paragraph(s, g)
    nomor = [1]

    def halaman(judul, isi):
        nomor[0] += 1
        kanvas.setFillColor(BIRU)
        kanvas.rect(0, H - 8, W, 8, stroke=0, fill=1)
        kepala = Paragraph(judul, gaya("j", 25, fontName="Helvetica-Bold", textColor=BIRU))
        _, t_ = kepala.wrap(W - 100, 100)
        kepala.drawOn(kanvas, 50, H - 40 - t_)
        f = Frame(44, 34, W - 88, H - 88 - t_, showBoundary=0)
        sisa = list(isi)
        f.addFromList(sisa, kanvas)
        if sisa:
            raise SystemExit(f"Isi slide tidak muat: {judul}")
        kanvas.setFont("Helvetica", 9)
        kanvas.setFillColor(colors.HexColor("#888888"))
        kanvas.drawString(50, 18, "Kelompok 5 | Lab Sains Data")
        kanvas.drawRightString(W - 50, 18, str(nomor[0]))
        kanvas.showPage()

    kanvas.setFillColor(BIRU)
    kanvas.rect(0, 0, W, H, stroke=0, fill=1)
    kanvas.setFillColor(colors.white)
    kanvas.setFont("Helvetica-Bold", 34)
    kanvas.drawString(60, 330, "Belanja bahan warung,")
    kanvas.drawString(60, 288, "diputuskan dengan data")
    kanvas.setFont("Helvetica", 15)
    kanvas.drawString(60, 235, "Tugas Besar Lab Sains Data | Bisnis Digital FEB UNDIP | Kelompok 5")
    for i, (nama, nim) in enumerate(x["anggota"]):
        kanvas.drawString(60, 160 - i * 22, f"{nama}  {nim}")
    kanvas.showPage()

    lebar = W - 100
    tbl = lambda nama, bagian, u=14: tabel(t[nama], [lebar * b for b in bagian], u)
    halaman("Setiap Minggu sore: berapa kilogram yang dibeli sekarang?", [
        P("Pengguna: pemilik warung makan yang belanja bahan sendiri, di 12 kabupaten/kota Jawa Tengah."),
        P("Keputusan: jumlah cabai rawit, cabai keriting, bawang merah, bawang putih, dan telur yang dibeli di awal minggu."),
        P(f"Contoh yang dipakai: kebutuhan 3, 2, 3, 1,5, dan 10 kg; anggaran {rp(t['anggaran'])} per minggu."),
        P("Profil warung ini asumsi simulasi, bukan hasil wawancara.", S)])
    halaman(f"{ribu(x['baris'])} harga harian resmi, diperbarui tiap Senin", [
        P(f"Sumber PIHPS Nasional, Bank Indonesia. {tgl(x['mulai'])} sampai {tgl(x['sampai'])}."),
        P("Alur: PIHPS → cek mutu → SQLite → analitik → dasbor dan memo."),
        P("Tabel: daerah, komoditas, kalender, hari_libur, harga."),
        P("Data ditolak bila ada baris ganda, harga tidak wajar, sel kosong di atas 5%, atau daerah tanpa data."),
        P("Jalan terjadwal terbukti dua kali, 7 dan 14 Desember, keduanya terlambat beberapa jam; jalan lain dipicu manual.", S)])
    label = [tgl(a)[:-5] for a, _ in x["mingguan"]["com_14"]][-30:]
    deret = lambda k: [v for _, v in x["mingguan"][k]][-30:]
    halaman("Apa yang terjadi: cabai paling bergejolak", [
        grafik(label, [("Cabai rawit merah", BIRU, deret("com_16")), ("Cabai merah keriting", ORANYE, deret("com_14"))],
               lebar, 240, 10),
        Spacer(1, 8), tbl("d3", [0.3, 0.17, 0.17, 0.17, 0.19], 11),
        P("Grafik: Kota Semarang, 30 minggu. Tabel: 12 daerah, seluruh periode.", S)])
    halaman("Mengapa: lonjakan cabai terjadi serentak", [
        tbl("diag", [0.28, 0.18, 0.18, 0.2, 0.16], 13), Spacer(1, 14),
        P("Saat satu daerah melonjak, sebagian besar daerah lain ikut melonjak untuk cabai."),
        P("Menjelang libur tidak terbukti membuat lonjakan cabai lebih sering."),
        P("Kejadian bersamaan, bukan bukti sebab.", S)])
    halaman(f"Minggu depan (mulai {tgl(x['depan']['com_14'][0])}), Kota Semarang", [
        tbl("depan", [0.28, 0.17, 0.37, 0.18], 15), Spacer(1, 16),
        P("Pada uji 20 minggu, model lebih baik hanya untuk bawang merah dan cabai keriting."),
        P("Baca kisarannya, bukan satu angkanya.")])
    halaman("Saran belanja, sesuai anggaran", [
        tbl("saran", [0.34, 0.22, 0.22, 0.22], 15), Spacer(1, 16),
        P(f"Total <b>{rp(t['total'])}</b> dari anggaran {rp(t['anggaran'])}."),
        P(t["potong"]),
        P("Simulasi 20 minggu: hanya 0,02% lebih murah daripada belanja bertahap. Penghematan belum terbukti.")])
    halaman("Modal per porsi: dari resep ke daftar belanja", [
        tbl("porsi", [0.3, 0.19, 0.16, 0.15, 0.2], 15), Spacer(1, 16),
        P("Pemilik warung mengisi resep dan harga jual; dasbor menghitung modal, sisa untung, dan belanja seminggu."),
        P("Resep dan harga jual di atas contoh buatan. Hanya lima bahan dihitung dari data.", S)])
    halaman("Rapor perkiraan: kapan tebakan kami bisa dipercaya", [
        tbl("rapor", [0.3, 0.26, 0.26, 0.18], 15), Spacer(1, 16),
        P("Kota Semarang, 20 minggu uji. Bawang dan telur jarang meleset jauh; kedua cabai harus dibaca hati-hati."),
        P("Kami menampilkan kelemahannya supaya pemilik tahu kapan perlu cek harga sendiri.")])
    akhir = max(r[0] for r in x["ulang"])
    ulang = {(r[0], r[1]): f"{ribu(r[2])} / {ribu(r[3])}" for r in x["ulang"]}
    pekan = sorted({r[0] for r in x["ulang"]})[-3:]
    halaman("Sistem mendeteksi saat modelnya melemah", [
        tabel([["Bahan"] + [f"Minggu {tgl(p)[:-5]}" for p in pekan]] +
              [[n] + [ulang.get((p, k), "-") for p in pekan] for k, n in BAHAN.items()],
              [lebar * 0.34] + [lebar * 0.66 / len(pekan)] * len(pekan), 15),
        P("MAE model / pembanding, Rp per kg, rata-rata 12 daerah. Makin kecil makin baik.", S), Spacer(1, 10),
        P(f"Bawang merah dan bawang putih kalah dua minggu sampai minggu {tgl(akhir)}, sehingga dilatih ulang."),
        P("Dua minggu terlalu sedikit untuk menyimpulkan.")])
    halaman("Memo minggu lalu dibandingkan kenyataan", [
        tbl("cek", [0.25, 0.14, 0.33, 0.14, 0.14], 14), Spacer(1, 16),
        P("Empat dari lima harga masuk kisaran; telur sedikit di atasnya."),
        P("Perkiraan tunggal cabai meleset lebih dari Rp9.000 per kg.")])
    halaman("Kapan alternatif lebih baik", [P("• " + s) for s in ALTERNATIF])
    halaman("Siapa menjelaskan apa (usulan)", [
        tabel([["Anggota", "Bagian"],
               [x["anggota"][0][0], "Pengguna dan keputusan, pembaruan terjadwal, prediksi dan rapornya, memo"],
               [x["anggota"][1][0], "Data, database, analitik deskriptif, dasbor"],
               [x["anggota"][2][0], "Diagnostik, mutu data, saran belanja dan modal per porsi, kapan alternatif lebih baik"]],
              [lebar * 0.36, lebar * 0.64], 15),
        Spacer(1, 16), P("Demo: python dasbor/app.py, lalu buka http://127.0.0.1:8501.")])
    kanvas.save()
    return nomor[0]


if __name__ == "__main__":
    data = muat()
    t_ = isi_tabel(data)
    print("laporan.pdf, halaman:", laporan(data, t_))
    print("slide.pdf, halaman:", slide(data, t_))
