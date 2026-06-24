@echo off 

:: Mengatur direktori kerja ke lokasi file bat ini berada 

cd /d "%~dp0" 

echo Menjalankan Script Otomasi Scraper STIKOM... 

:: Mengaktifkan virtual environment jika tersedia

if exist "venv\Scripts\activate.bat" (
    call "venv\Scripts\activate.bat"
)

:: Menjalankan file Python 

python index.py 

:: Menutup virtual environment hanya jika berhasil aktif

if defined VIRTUAL_ENV (
    call deactivate
)

echo Selesai! 

Pause 
