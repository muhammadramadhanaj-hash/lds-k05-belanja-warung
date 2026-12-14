"""Menyusun memo-keputusan.pdf (satu halaman) dari angka di harga.sqlite.

    python etl/bangun.py
    python memo/buat_memo.py
"""
import sqlite3
from datetime import date, timedelta
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

AKAR = Path(__file__).resolve().parent.parent
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
PENDEK = {"com_16": "Cabai rawit merah", "com_14": "Cabai merah keriting", "com_11": "Bawang merah",
          "com_12": "Bawang putih", "com_10": "Telur ayam"}


def tgl(s):
    d = date.fromisoformat(s)
    return f"{d.day} {BULAN[d.month - 1]} {d.year}"


def rp(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")


def angka(x, d=0):
    return f"{x:.{d}f}".replace(".", ",")


def kg(x):
    return f"{x:g}".replace(".", ",")


def main():
    con = sqlite3.connect(f"file:{(AKAR / 'harga.sqlite').as_posix()}?mode=ro", uri=True)
    d = con.execute("SELECT kode_daerah FROM daerah WHERE nama = 'Kota Semarang'").fetchone()[0]
    sampai = con.execute("SELECT MAX(tanggal) FROM harga").fetchone()[0]
    saran = con.execute("""SELECT kode_komoditas, beli_awal_kg, beli_tunda_kg, harga_awal, harga_tunda,
        total_daerah, anggaran, awal_minggu, perubahan_persen FROM saran WHERE kode_daerah = ?""", (d,)).fetchall()
    saran.sort(key=lambda r: list(PENDEK).index(r[0]))
    minggu = saran[0][7]
    potong = [f"{PENDEK[k].lower()} {kg(x)} kg" for k, x in con.execute(
        "SELECT kode_komoditas, dikurangi_kg FROM saran WHERE kode_daerah = ? AND dikurangi_kg > 0", (d,))]
    akhir_minggu = (date.fromisoformat(minggu) + timedelta(days=6)).isoformat()
    total, anggaran = saran[0][5], saran[0][6]

    # deskriptif: cabai merah keriting, dua minggu terakhir
    dua = con.execute("""SELECT awal_minggu, rata FROM harga_mingguan WHERE kode_daerah = ? AND kode_komoditas = 'com_14'
        ORDER BY awal_minggu DESC LIMIT 2""", (d,)).fetchall()
    ubah = 100 * (dua[0][1] / dua[1][1] - 1)
    # diagnostik: kebersamaan lonjakan cabai rawit (query G2)
    sql = (AKAR / "sql" / "diagnostik" / "G2-naik-serentak.sql").read_text(encoding="utf-8").strip().rstrip(";")
    g2 = {r[1]: r[3] for r in con.execute(sql) if r[0] == "Cabai Rawit Merah"}
    ikut, tidak = g2["Daerah acuan naik >10%"], g2["Daerah acuan tidak naik >10%"]
    # prediktif: cabai merah keriting
    p = con.execute("""SELECT prediksi, batas_bawah, batas_atas FROM prediksi_depan
        WHERE kode_daerah = ? AND kode_komoditas = 'com_14'""", (d,)).fetchone()
    meleset = con.execute("""SELECT mae_model FROM evaluasi WHERE kode_daerah = ? AND kode_komoditas = 'com_14'""", (d,)).fetchone()[0]
    menang = dict(con.execute("SELECT kode_komoditas, mae_model < mae_baseline FROM evaluasi WHERE kode_daerah IS NULL"))
    kalah = [PENDEK[k].lower() for k in PENDEK if not menang[k]]
    # minggu penuh terbaru yang sudah dinilai ulang
    pekan = con.execute("SELECT MAX(awal_minggu) FROM evaluasi_ulang").fetchone()[0]
    lemah = dict(con.execute("SELECT kode_komoditas, mae_model >= mae_baseline FROM evaluasi_ulang WHERE awal_minggu = ?", (pekan,)))
    kalah_baru = [PENDEK[k].lower() for k in PENDEK if lemah.get(k)]
    con.close()

    gaya = getSampleStyleSheet()
    isi = ParagraphStyle("isi", parent=gaya["BodyText"], fontName="Helvetica", fontSize=10.5, leading=14.5, spaceAfter=4)
    judul = ParagraphStyle("judul", parent=gaya["Title"], fontName="Helvetica-Bold", fontSize=15, alignment=0, spaceAfter=6)
    sub = ParagraphStyle("sub", parent=isi, fontName="Helvetica-Bold", fontSize=11.5, spaceBefore=8)
    cerita = [Paragraph("Memo belanja bahan warung", judul),
              Paragraph(f"Untuk: pemilik warung makan di Kota Semarang<br/>Minggu: {tgl(minggu)} sampai {tgl(akhir_minggu)}<br/>"
                        f"Data harga sampai {tgl(sampai)}. Dari: Kelompok 5 Lab Sains Data.", isi),
              Paragraph("Saran minggu ini", sub),
              Paragraph(f"Perkiraan belanja lima bahan <b>{rp(total)}</b>, "
                        f"{'masih di bawah' if total <= anggaran else 'melebihi'} anggaran {rp(anggaran)}."
                        + (f" <b>Agar muat di anggaran, jumlahnya sudah dikurangi dari kebutuhan seminggu: {', '.join(potong)}.</b>"
                           if potong else ""), isi)]
    baris = [["Bahan", "Beli di awal minggu", "Beli di tengah minggu", "Perkiraan biaya"]]
    for k, awal, tunda, ha, ht, *_ in saran:
        baris.append([PENDEK[k], f"{kg(awal)} kg", f"{kg(tunda)} kg", rp(awal * ha + tunda * ht)])
    t = Table(baris, colWidths=[5.2 * cm, 4 * cm, 4 * cm, 3.6 * cm])
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 9.5), ("FONT", (0, 1), (-1, -1), "Helvetica", 10),
                           ("LINEBELOW", (0, 0), (-1, 0), 1, colors.black), ("LINEBELOW", (0, 1), (-1, -1), 0.4, colors.lightgrey),
                           ("ALIGN", (1, 0), (-1, -1), "RIGHT"), ("LEFTPADDING", (0, 0), (0, -1), 0)]))
    cerita += [t, Paragraph("Dasar angkanya", sub),
               Paragraph(f"<b>Yang terjadi.</b> Cabai merah keriting rata-rata {rp(dua[0][1])} per kg pada minggu yang mulai {tgl(dua[0][0])} (data sampai {tgl(sampai)}), "
                         f"{'naik' if ubah >= 0 else 'turun'} {angka(abs(ubah), 1)}% dari minggu sebelumnya. (Dasbor: halaman Harga)", isi),
               Paragraph(f"<b>Yang menyertai.</b> Saat cabai rawit melonjak lebih dari 10% di satu daerah, {angka(ikut)}% daerah lain ikut melonjak; "
                         f"saat tidak, hanya {angka(tidak)}%. Ini kejadian bersamaan, belum tentu sebab. (Dasbor: halaman Kenapa naik?, pilih cabai rawit merah)", isi),
               Paragraph(f"<b>Minggu depan.</b> Cabai merah keriting diperkirakan {rp(p[0])} per kg, kemungkinan antara {rp(p[1])} dan {rp(p[2])}. "
                         f"Pada uji sebelumnya, perkiraan untuk Semarang rata-rata meleset sekitar {rp(meleset)}. (Dasbor: halaman Perkiraan)", isi),
               Paragraph(f"<b>Tindakan.</b> Jumlah pada tabel di atas, dengan total {rp(total)}. (Dasbor: halaman Belanja minggu ini)", isi),
               Paragraph("Kapan saran ini tidak berlaku", sub),
               Paragraph("Kebutuhan, lama simpan, dan anggaran pada memo ini masih perkiraan kami, bukan angka dari warung Anda. "
                         "Harga yang dipakai adalah rata-rata pasar tradisional, bukan harga pedagang langganan. "
                         f"Perkiraan harga tidak lebih baik daripada menganggap harga sama dengan minggu ini untuk {', '.join(kalah)}. "
                         + (f"Pada minggu yang mulai {tgl(pekan)}, perkiraan juga kalah untuk {', '.join(kalah_baru)}; "
                            "untuk bahan itu lebih aman berpegang pada harga hari ini. " if kalah_baru else "") +
                         "Pada uji kami, aturan beli ini hampir tidak menghemat biaya dibanding membeli bertahap. "
                         "Bila ada lonjakan mendadak, hari besar, atau stok pasar kosong, periksa harga langsung sebelum belanja.", isi),
               Spacer(1, 8),
               Paragraph("Sumber harga: PIHPS Nasional, Bank Indonesia.", ParagraphStyle("kecil", parent=isi, fontSize=8.5, textColor=colors.grey))]
    dok = SimpleDocTemplate(str(AKAR / "memo-keputusan.pdf"), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.8 * cm, bottomMargin=1.6 * cm, title="Memo keputusan belanja", author="Kelompok 5")
    dok.build(cerita)
    print("memo-keputusan.pdf, halaman:", dok.page)


if __name__ == "__main__":
    main()
