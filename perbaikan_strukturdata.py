daftar_kontak = []

def menambahkan_kontak():
    nama = input("Masukkan nama: ")
    nomor = input("Masukkan nomor HP: ")
    email = input("Masukkan email: ")
    
    kontak = {
        "nama": nama,
        "nomor": nomor,
        "email": email
    }
    
    daftar_kontak.append(kontak)
    print("Kontak berhasil ditambahkan!\n")

def menampilkan_kontak():
    if not daftar_kontak:
        print("Belum ada kontak disimpan.\n")
    else:
        print("Daftar Kontak:")
        for i, kontak in enumerate(daftar_kontak, start=1):
            print(f"{i}. Nama: {kontak['nama']}, Nomor: {kontak['nomor']}, Email: {kontak['email']}")
        print()

def cari_kontak():
    keyword = input("Cari nama siapa? ")
    ditemukan = False
    for kontak in daftar_kontak:
        if kontak['nama'].lower() == keyword.lower():
            print(f"Ketemu! Nama: {kontak['nama']}, Nomor: {kontak['nomor']}, Email: {kontak['email']}\n")
            ditemukan = True
            break
    if not ditemukan:
        print("Kontak tidak ditemukan.\n")

def menu():
    while True:
        print("=== Menu Manajemen Kontak ===")
        print("1. Menambahkan Kontak")
        print("2. Menampilkan Semua Kontak")
        print("3. Cari Kontak")
        print("4. Keluar")
    
        pilihan = input("Pilih menu (1/2/3/4): ")
    
        if pilihan == "1":
            menambahkan_kontak()
        elif pilihan == "2":
            menampilkan_kontak()
        elif pilihan == "3":
            cari_kontak()
        elif pilihan == "4":
            print("Terimakasih!")
            break
        else:
            print("Pilihan nggak valid. Coba lagi ya!\n")

menu()