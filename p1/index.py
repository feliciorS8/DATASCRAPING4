import os 

# 1. Fungsi untuk mengecek dan membuat folder
def buat_folder(nama_folder):
    if not os.path.exists(nama_folder):
        os.mkdir(nama_folder)
        print(f"folder '{nama_folder}' berhasil dibuat.")
    else:
        print(f"folder '{nama_folder}' sudah ada.")
    
# Memanggil fungsi folder (namanya disamakan dengan path file di bawah)
buat_folder("Data_Scraping")

# 2. Fungsi membuat dan mengisi file 
def simpan_data(nama_file, isi_teks): 
    # 'a' berarti append (menambah tanpa menghapus isi lama) 
    with open(nama_file, 'a') as f: 
        f.write(isi_teks + "\n") 
    print(f"Data berhasil disimpan ke {nama_file}") 
 
# Menjalankan fungsi simpan 
path_file = "Data_Scraping/hasil.txt" 
simpan_data(path_file, "Contoh hasil scraping dari quotes.toscrape.com")