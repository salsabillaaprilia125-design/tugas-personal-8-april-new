
from collections import deque

history = []
download_queue = deque()

total_halaman = 0
download_selesai = 0

def kunjungi_halaman():
    global total_halaman
    url = input("Masukkan URL: ")
    history.append(url)
    total_halaman += 1
    print("Halaman berhasil dikunjungi.")

def back():
    if history:
        halaman = history.pop()
        print("Kembali dari:", halaman)
    else:
        print("History kosong.")

def tampilkan_history():
    if history:
        print("\nRiwayat Halaman:")
        for halaman in reversed(history):
            print(halaman)
    else:
        print("History kosong.")

def tambah_download():
    file = input("Masukkan nama file: ")
    download_queue.append(file)
    print("File ditambahkan ke antrian download.")

def proses_download():
    global download_selesai

    if download_queue:
        file = download_queue.popleft()
        download_selesai += 1
        print("Download selesai:", file)
    else:
        print("Tidak ada file dalam antrian.")

def tampilkan_download():
    if download_queue:
        print("\nAntrian Download:")
        for file in download_queue:
            print(file)
    else:
        print("Antrian download kosong.")

def statistik():
    print("\n===== STATISTIK =====")
    print("Jumlah halaman yang pernah dikunjungi :", total_halaman)
    print("Jumlah halaman dalam history         :", len(history))
    print("Jumlah file selesai download         :", download_selesai)
    print("Jumlah file menunggu download        :", len(download_queue))

while True:
    print("\n===== MENU =====")
    print("1. Kunjungi Halaman")
    print("2. Back")
    print("3. Tampilkan History")
    print("4. Tambah Download")
    print("5. Proses Download")
    print("6. Tampilkan Queue Download")
    print("7. Statistik")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        kunjungi_halaman()

    elif pilihan == "2":
        back()

    elif pilihan == "3":
        tampilkan_history()

    elif pilihan == "4":
        tambah_download()

    elif pilihan == "5":
        proses_download()

    elif pilihan == "6":
        tampilkan_download()

    elif pilihan == "7":
        statistik()

    elif pilihan == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")