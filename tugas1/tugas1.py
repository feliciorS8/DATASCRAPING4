import os

# Daftar 5 folder kategori asli dari quotes.toscrape.com beserta URL targetnya yang berbeda
target_scraping = {
    "Scrape_Love": "https://quotes.toscrape.com/tag/love/",
    "Scrape_Life": "https://quotes.toscrape.com/tag/life/",
    "Scrape_Inspirational": "https://quotes.toscrape.com/tag/inspirational/",
    "Scrape_Humor": "https://quotes.toscrape.com/tag/humor/",
    "Scrape_Books": "https://quotes.toscrape.com/tag/books/"
}

# Fungsi mengecek dan membuat folder (Acuan: Modul Langkah 2)
def buat_folder(nama_folder):
    # Validasi awal sebelum folder dibuat (menampilkan False jika tidak ditemukan)
    print(f"Cek folder '{nama_folder}': {os.path.exists(nama_folder)}")
    
    if not os.path.exists(nama_folder):
        os.mkdir(nama_folder)
        # Validasi sukses setelah folder dibuat (menampilkan True)
        print(f"Cek folder '{nama_folder}' setelah dibuat: {os.path.exists(nama_folder)}")

# Fungsi mengecek dan mengisi file (Langkah 3)
def simpan_data(nama_file, isi_teks):
    # Validasi awal sebelum file dibuat (menampilkan False jika tidak ditemukan)
    print(f"Cek file '{nama_file}': {os.path.exists(nama_file)}")
    
    if not os.path.exists(nama_file):
        # Mode 'a' (append) sesuai dengan instruksi asli di modul praktikum
        with open(nama_file, 'a') as f:
            f.write(isi_teks + "\n")
        # Validasi sukses setelah file dibuat (menampilkan True)
        print(f"Cek file '{nama_file}' setelah dibuat: {os.path.exists(nama_file)}")

# ==================== PROGRAM UTAMA ====================
print("=== MEMULAI VALIDASI DAN PEMBUATAN STRUKTUR SCRAPING ===")

# Loop untuk membaca setiap pasang nama folder (kategori) dan link URL-nya
for folder, link in target_scraping.items():
    print(f"\n[PROSES KATEGORI: {folder.upper()}]")
    buat_folder(folder)
    
    # Loop dalam untuk membuat 5 file teks berbeda di setiap folder
    for j in range(1, 6):
        path_file_lengkap = f"{folder}/data_halaman_{j}.txt"
        
        # Konten teks yang memasukkan link berbeda secara dinamis tiap direktori
        konten_data = f"Log Data Scraping\nTarget URL: {link}\nData halaman ke-{j} berhasil di-generate."
        
        simpan_data(path_file_lengkap, konten_data)
        print("-" * 40)  # Garis pembatas output terminal biar rapi