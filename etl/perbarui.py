"""Pembaruan data mingguan: ambil dari PIHPS, cek mutu, muat, evaluasi ulang, catat di log.

    python etl/perbarui.py                      ambil data baru dari PIHPS
    python etl/perbarui.py --masukan berkas.csv pakai CSV buatan anggota (kolom sama dengan harga.csv)

Bila batas mutu dilanggar, data TIDAK dimuat, log berisi PERINGATAN, dan skrip keluar dengan kode 1.
"""
import argparse
import csv
import json
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
HARGA = AKAR / "data" / "sumber" / "harga.csv"
LOG = AKAR / "log" / "pembaruan.md"
EVALUASI = AKAR / "model" / "evaluasi-ulang.csv"
BASIS = "https://www.bi.go.id/hargapangan/WebSite/TabelHarga"
PROVINSI = 14  # Jawa Tengah
WIB = timezone(timedelta(hours=7))
KOLOM = ["tanggal", "kode_daerah", "kode_komoditas", "harga"]

# Batas mutu (alasannya ditulis di README)
MAKS_GANDA = 0
MAKS_TIDAK_SAH = 0
HARGA_WAJAR = (5_000, 300_000)
MAKS_KOSONG_PERSEN = 5.0
TINJAU_ULANG_HARI = 14  # hari lama yang diambil ulang untuk menangkap revisi


def ambil(url):
    for coba in range(1, 4):
        try:
            permintaan = urllib.request.Request(url, headers={"User-Agent": "lds-pembaruan-data/1.0"})
            with urllib.request.urlopen(permintaan, timeout=120) as r:
                return json.load(r)
        except Exception:
            if coba == 3:
                raise
            time.sleep(10 * coba)


def dari_pihps(mulai, selesai, daerah, komoditas):
    """Mengembalikan (baris, jumlah_sel_kosong). komoditas: {nama: kode}."""
    baris, sel = [], {}
    for kode_daerah in daerah:
        q = urllib.parse.urlencode(dict(
            price_type_id=1, comcat_id=",".join(komoditas.values()), province_id=PROVINSI,
            regency_id=kode_daerah, market_id="", tipe_laporan=1,
            start_date=mulai.isoformat(), end_date=selesai.isoformat()))
        for r in ambil(f"{BASIS}/GetGridDataDaerah?{q}").get("data", []):
            if r.get("level") != 2:
                continue
            kode = komoditas[r["name"].strip()]
            for kunci, nilai in r.items():
                try:
                    tgl = datetime.strptime(kunci, "%d/%m/%Y").date().isoformat()
                except ValueError:
                    continue
                sel[tgl, kode_daerah, kode] = None if nilai in (None, "", "-") else str(nilai).replace(",", "")
        time.sleep(0.5)
    # tanggal yang belum berisi harga di daerah mana pun belum dianggap terbit
    terbit = {t for (t, _, _), v in sel.items() if v is not None}
    kosong = 0
    for (t, d, k), v in sel.items():
        if t not in terbit:
            continue
        if v is None:
            kosong += 1
        else:
            baris.append((t, str(d), k, v))
    return baris, kosong


def baca(berkas):
    with open(berkas, encoding="utf-8-sig", newline="") as f:
        return [tuple(r[k].strip() for k in KOLOM) for r in csv.DictReader(f)]


def periksa(baris, kosong, daerah):
    kunci = [r[:3] for r in baris]
    ganda = len(kunci) - len(set(kunci))
    tidak_sah = sum(not r[3].isdigit() or not HARGA_WAJAR[0] <= int(r[3]) <= HARGA_WAJAR[1] for r in baris)
    persen_kosong = 100 * kosong / (len(baris) + kosong) if baris or kosong else 0.0
    hilang = set(map(str, daerah)) - {r[1] for r in baris} if baris else set()
    alasan = []
    if ganda > MAKS_GANDA:
        alasan.append(f"{ganda} baris ganda")
    if tidak_sah > MAKS_TIDAK_SAH:
        alasan.append(f"{tidak_sah} harga tidak sah atau di luar Rp5.000-Rp300.000")
    if persen_kosong > MAKS_KOSONG_PERSEN:
        alasan.append(f"sel kosong {persen_kosong:.1f}% (batas {MAKS_KOSONG_PERSEN:.0f}%)")
    if hilang:
        alasan.append(f"{len(hilang)} daerah tanpa data")
    return ganda, persen_kosong, alasan


def tulis_log(baru, revisi, ganda, kosong, mae, status):
    LOG.parent.mkdir(exist_ok=True)
    if not LOG.exists():
        LOG.write_text(
            "# Log Pembaruan Data\n\nSatu baris per jalannya `etl/perbarui.py`. Jangan diubah selain menambah catatan tindakan.\n"
            "MAE: rata-rata lima bahan pada minggu terbaru yang dinilai (model / pembanding), Rp/kg.\n\n"
            "| waktu (WIB) | baris baru | direvisi | ganda | kosong | MAE model / pembanding | status |\n"
            "|---|---:|---:|---:|---:|---|---|\n", encoding="utf-8", newline="\n")
    waktu = datetime.now(WIB).strftime("%Y-%m-%d %H.%M")
    with open(LOG, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"| {waktu} | {baru} | {revisi} | {ganda} | {kosong:.1f}% | {mae} | {status.replace('|', '/')} |\n")
    print(waktu, status)


def mae_terbaru():
    if not EVALUASI.exists():
        return "-"
    with open(EVALUASI, encoding="utf-8", newline="") as f:
        r = list(csv.DictReader(f))
    if not r:
        return "-"
    akhir = max(x["awal_minggu"] for x in r)
    pilih = [x for x in r if x["awal_minggu"] == akhir]
    rata = lambda k: sum(float(x[k]) for x in pilih) / len(pilih)
    return f"{rata('mae_model'):,.0f} / {rata('mae_baseline'):,.0f} (minggu {akhir})".replace(",", ".")


def simpan_harga(data):
    """Urutan baris lama dipertahankan dan baris baru ditambahkan di akhir, supaya perubahan mudah dibaca di Git."""
    with open(HARGA, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(KOLOM)
        w.writerows((*k, v) for k, v in data.items())


def jalankan(skrip):
    subprocess.run([sys.executable, str(AKAR / skrip)], check=True, cwd=AKAR, stdout=subprocess.DEVNULL)


def bangun():
    for skrip in ["etl/muat.py", "model/latih.py", "model/evaluasi_ulang.py", "preskriptif/saran_belanja.py"]:
        jalankan(skrip)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--masukan", type=Path, help="CSV data baru sebagai pengganti pengambilan dari PIHPS")
    arg = ap.parse_args()

    lama = {r[:3]: r[3] for r in baca(HARGA)}
    with open(AKAR / "data" / "sumber" / "daerah.csv", encoding="utf-8-sig", newline="") as f:
        daerah = [int(r["kode_daerah"]) for r in csv.DictReader(f)]
    with open(AKAR / "data" / "sumber" / "komoditas.csv", encoding="utf-8-sig", newline="") as f:
        komoditas = {r["nama"]: r["kode_komoditas"] for r in csv.DictReader(f)}
    terakhir = date.fromisoformat(max(k[0] for k in lama))
    # hari berjalan belum tentu lengkap, jadi tidak diambil
    kemarin = datetime.now(WIB).date() - timedelta(days=1)

    try:
        if arg.masukan:
            baris, kosong = baca(arg.masukan), 0
            kosong = sum(not r[3] for r in baris)
            baris = [r for r in baris if r[3]]
        else:
            baris, kosong = dari_pihps(terakhir - timedelta(days=TINJAU_ULANG_HARI), kemarin, daerah, komoditas)
    except Exception as e:
        tulis_log(0, 0, 0, 0.0, "-", f"GAGAL mengambil data: {type(e).__name__}")
        return 1
    if not baris:
        tulis_log(0, 0, 0, 0.0, "-", "PERINGATAN: sumber tidak mengembalikan data")
        return 1

    ganda, persen_kosong, alasan = periksa(baris, kosong, daerah)
    if alasan:
        tulis_log(0, 0, ganda, persen_kosong, "-", "PERINGATAN: " + "; ".join(alasan) + "; data tidak dimuat")
        return 1

    data = dict(lama)
    baru = revisi = 0
    for r in sorted(baris, key=lambda x: (x[0], int(x[1]), x[2])):
        if r[:3] not in data:
            baru += 1
        elif data[r[:3]] != r[3]:
            revisi += 1
        data[r[:3]] = r[3]

    cadangan = HARGA.read_bytes()
    cadangan_model = {p: p.read_bytes() for p in [EVALUASI, AKAR / "model" / "koefisien.json"] if p.exists()}
    try:
        if baru or revisi:
            simpan_harga(data)
        bangun()
    except subprocess.CalledProcessError as e:
        HARGA.write_bytes(cadangan)
        for p, isi in cadangan_model.items():
            p.write_bytes(isi)
        tulis_log(0, 0, ganda, persen_kosong, "-", f"GAGAL saat memproses ({Path(e.cmd[-1]).name}); data dikembalikan")
        return 1

    status = "OK" if baru or revisi else "OK, tidak ada data baru"
    if revisi:
        status += f"; {revisi} harga lama direvisi sumber"
    if baru:
        status += f"; data sampai {max(k[0] for k in data)}"
    tulis_log(baru, revisi, ganda, persen_kosong, mae_terbaru(), status)
    return 0


if __name__ == "__main__":
    sys.exit(main())
