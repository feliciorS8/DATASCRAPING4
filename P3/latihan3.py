import requests
from bs4 import BeautifulSoup
import mysql.connector
import os
from datetime import datetime


# =====================================
# Fungsi Membuat Folder & Log
# =====================================
def tulis_log(pesan):
    os.makedirs("Logs", exist_ok=True)

    with open("Logs/log_db.txt", "a", encoding="utf-8") as file:
        file.write(f"[{datetime.now()}] {pesan}\n")


# =====================================
# Koneksi Database
# =====================================
def koneksi_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="dijahaechan",   # Sesuaikan password MySQL
        database="db_scraping4"   # Sesuaikan nama database
    )


# =====================================
# Fungsi Scraping
# =====================================
def scraping_to_mysql():

    url = "https://inet.detik.com/"

    headers = {
        "User-Agent":
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137 Safari/537.36"
    }

    db = None
    cursor = None

    print("=" * 60)
    print("Memulai proses scraping Detik Inet...")
    print("=" * 60)

    try:

        # ==============================
        # Ambil Halaman Utama
        # ==============================
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            raise Exception(
                f"Gagal mengakses website. Status Code : {response.status_code}"
            )

        soup = BeautifulSoup(response.text, "html.parser")

        berita_list = soup.select('a[class*="ph_newsfeed_d"]')

        if not berita_list:
            raise Exception("Data berita tidak ditemukan.")

        # ==============================
        # Koneksi Database
        # ==============================
        db = koneksi_db()
        cursor = db.cursor()

        jumlah_insert = 0

        # ==============================
        # Ambil 20 Berita Terbaru
        # ==============================
        for berita in berita_list[:20]:

            judul = " ".join(berita.get_text().split())

            link = berita.get("href")

            img = berita.find("img")
            url_gambar = img.get("src") if img else None

            tanggal_scraping = datetime.now()

            # ==========================
            # Validasi Duplicate
            # ==========================
            sql_check = """
            SELECT COUNT(*)
            FROM tbl_berita
            WHERE judul = %s
            """

            cursor.execute(sql_check, (judul,))
            jumlah = cursor.fetchone()[0]

            if jumlah == 0:

                # ======================
                # Deep Scraping Isi Berita
                # ======================
                try:

                    detail = requests.get(
                        link,
                        headers=headers,
                        timeout=10
                    )

                    soup_detail = BeautifulSoup(
                        detail.text,
                        "html.parser"
                    )

                    body = soup_detail.select_one(".detail__body-text")

                    if body:
                        isi_berita = body.get_text(
                            separator=" ",
                            strip=True
                        )
                    else:
                        isi_berita = "Isi berita tidak ditemukan"

                except Exception as e:
                    isi_berita = f"Gagal mengambil isi berita : {e}"

                # ======================
                # Insert Database
                # ======================
                sql_insert = """
                INSERT INTO tbl_berita
                (
                    judul,
                    url_link,
                    url_gambar,
                    isi_berita,
                    waktu_scraping
                )
                VALUES
                (%s,%s,%s,%s,%s)
                """

                value = (
                    judul,
                    link,
                    url_gambar,
                    isi_berita,
                    tanggal_scraping
                )

                cursor.execute(sql_insert, value)

                jumlah_insert += 1

                print(f"✓ Berhasil : {judul}")

                tulis_log(f"Berhasil menyimpan berita : {judul}")

            else:

                print(f"⚠ Sudah ada : {judul}")

                tulis_log(f"Duplicate, tidak disimpan : {judul}")

        # ==============================
        # Simpan Database
        # ==============================
        db.commit()

        print("=" * 60)
        print(f"Total data baru tersimpan : {jumlah_insert}")
        print("=" * 60)

        tulis_log(f"Sinkronisasi selesai. Total data baru : {jumlah_insert}")

    except mysql.connector.Error as err:

        print(f"Database Error : {err}")

        tulis_log(f"Database Error : {err}")

        if db:
            db.rollback()

    except Exception as e:

        print(f"Error : {e}")

        tulis_log(f"Error : {e}")

        if db:
            db.rollback()

    finally:

        if cursor is not None:
            cursor.close()

        if db is not None and db.is_connected():
            db.close()

        print("Koneksi database ditutup.")


# =====================================
# Program Utama
# =====================================
if __name__ == "__main__":
    scraping_to_mysql()