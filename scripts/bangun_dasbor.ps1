# Membuat dashboard\index.html (satu berkas, data tertanam) dari CSV hasil ambil_data_pihps.ps1
param(
    [string]$Masukan = "$PSScriptRoot\..\data\mentah\harga_jateng_2025_2026.csv",
    [string]$Keluaran = "$PSScriptRoot\..\dashboard\index.html"
)
$ErrorActionPreference = 'Stop'
$rows = Import-Csv $Masukan
if (-not $rows) { throw 'CSV kosong.' }

$tanggal = @($rows.tanggal | Sort-Object -Unique)
$daerah = @($rows.daerah | Sort-Object -Unique)
$bahan = @($rows.nama_komoditas | Sort-Object -Unique)
$nilai = @{}
foreach ($r in $rows) { $nilai["$($r.daerah)|$($r.nama_komoditas)|$($r.tanggal)"] = [int]$r.harga }

function ConvertTo-DaftarTeks($daftar) { '[' + (($daftar | ForEach-Object { '"' + ($_ -replace '\\', '\\' -replace '"', '\"' -replace '<', '<') + '"' }) -join ',') + ']' }

$harga = foreach ($d in $daerah) {
    $perBahan = foreach ($b in $bahan) {
        $deret = foreach ($t in $tanggal) {
            $k = "$d|$b|$t"
            if ($nilai.ContainsKey($k)) { $nilai[$k] } else { 'null' }
        }
        '[' + ($deret -join ',') + ']'
    }
    '[' + ($perBahan -join ',') + ']'
}
$json = '{"tanggal":' + (ConvertTo-DaftarTeks $tanggal) + ',"daerah":' + (ConvertTo-DaftarTeks $daerah) +
        ',"bahan":' + (ConvertTo-DaftarTeks $bahan) + ',"harga":[' + ($harga -join ',') + ']}'

$utf8 = New-Object Text.UTF8Encoding($false)
$template = [IO.File]::ReadAllText("$PSScriptRoot\dasbor_template.html", $utf8)
$jalur = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Keluaran)
New-Item -ItemType Directory -Force (Split-Path $jalur) | Out-Null
[IO.File]::WriteAllText($jalur, $template.Replace('__DATA__', $json), $utf8)
Write-Host "Dasbor dibuat: $jalur ($($rows.Count) baris, $($daerah.Count) daerah, $($tanggal.Count) tanggal)"
