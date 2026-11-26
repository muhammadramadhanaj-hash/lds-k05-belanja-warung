# Mengambil harga harian pasar tradisional dari PIHPS Nasional (Bank Indonesia)
# untuk semua kabupaten/kota Jawa Tengah yang tersedia di PIHPS.
#
# Contoh:
#   .\scripts\ambil_data_pihps.ps1 -Mulai 2026-09-01 -Selesai 2026-11-26 -Keluaran data\sampel\harga_jateng_sampel.csv
param(
    [Parameter(Mandatory)][datetime]$Mulai,
    [Parameter(Mandatory)][datetime]$Selesai,
    [Parameter(Mandatory)][string]$Keluaran
)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$ProgressPreference = 'SilentlyContinue'

$basis = 'https://www.bi.go.id/hargapangan/WebSite/TabelHarga'
$provinsi = 14  # Jawa Tengah
$komoditas = [ordered]@{
    'Telur Ayam Ras Segar'       = 'com_10'
    'Bawang Merah Ukuran Sedang' = 'com_11'
    'Bawang Putih Ukuran Sedang' = 'com_12'
    'Cabai Merah Keriting'       = 'com_14'
    'Cabai Rawit Merah'          = 'com_16'
}

function Get-Pihps([string]$Url) {
    for ($coba = 1; $coba -le 3; $coba++) {
        try { return Invoke-RestMethod -Uri $Url -TimeoutSec 120 }
        catch {
            if ($coba -eq 3) { throw }
            Start-Sleep -Seconds (5 * $coba)
        }
    }
}

$daerah = (Get-Pihps "$basis/GetRefRegency?price_type_id=1&ref_prov_id=$provinsi").data
if (-not $daerah) { throw 'Daftar daerah kosong.' }

$baris = New-Object System.Collections.Generic.List[object]
$inv = [Globalization.CultureInfo]::InvariantCulture
foreach ($d in $daerah) {
    $nama = $d.name.Trim()
    $awal = $Mulai
    $jumlah = 0
    # Diminta per tiga bulan supaya server tidak kehabisan waktu
    while ($awal -le $Selesai) {
        $akhir = $awal.AddMonths(3).AddDays(-1)
        if ($akhir -gt $Selesai) { $akhir = $Selesai }
        $url = "$basis/GetGridDataDaerah?price_type_id=1&comcat_id=$($komoditas.Values -join ',')" +
               "&province_id=$provinsi&regency_id=$($d.id)&market_id=&tipe_laporan=1" +
               "&start_date=$($awal.ToString('yyyy-MM-dd'))&end_date=$($akhir.ToString('yyyy-MM-dd'))"
        $hasil = Get-Pihps $url
        foreach ($r in ($hasil.data | Where-Object { $_.level -eq 2 })) {
            $bahan = $r.name.Trim()
            if (-not $komoditas.Contains($bahan)) { throw "Komoditas tak dikenal: $bahan" }
            foreach ($p in $r.PSObject.Properties) {
                if ($p.Name -notmatch '^\d{2}/\d{2}/\d{4}$') { continue }
                if (-not $p.Value -or $p.Value -eq '-') { continue }
                $baris.Add([pscustomobject]@{
                    tanggal        = [datetime]::ParseExact($p.Name, 'dd/MM/yyyy', $inv).ToString('yyyy-MM-dd')
                    kode_komoditas = $komoditas[$bahan]
                    nama_komoditas = $bahan
                    harga          = [int]($p.Value -replace ',', '')
                    satuan         = 'kg'
                    kode_daerah    = $d.id
                    daerah         = $nama
                })
                $jumlah++
            }
        }
        $awal = $akhir.AddDays(1)
        Start-Sleep -Milliseconds 500
    }
    Write-Host "$nama : $jumlah baris"
}

if ($baris.Count -eq 0) { throw 'Tidak ada data.' }
$jalur = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Keluaran)
New-Item -ItemType Directory -Force (Split-Path $jalur) | Out-Null
$teks = $baris | Sort-Object daerah, tanggal, kode_komoditas | ConvertTo-Csv -NoTypeInformation
[IO.File]::WriteAllLines($jalur, [string[]]$teks, (New-Object Text.UTF8Encoding($false)))
Write-Host "Selesai: $($baris.Count) baris, $($daerah.Count) daerah -> $jalur"
