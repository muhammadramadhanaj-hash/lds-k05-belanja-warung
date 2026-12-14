@echo off
rem Klik dua kali: membuat dasbor.html dari data terbaru lalu membukanya. Tidak perlu server.
cd /d "%~dp0"
set PY=python
where py >nul 2>nul && set PY=py
echo Menyiapkan dasbor, tunggu sebentar...
%PY% etl\bangun.py >nul || goto gagal
%PY% dasbor\app.py --ekspor || goto gagal
start "" "%~dp0dasbor.html"
exit /b 0
:gagal
echo.
echo Gagal menyiapkan dasbor. Foto pesan di atas lalu kirim ke anggota kelompok.
pause
exit /b 1
