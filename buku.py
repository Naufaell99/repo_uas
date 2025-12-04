# DATABASE BUKU (list )
database_buku = [
    {"kode": "po1", "judul": "Python Dasar", "penulis": "naufalkurnia", "stok": 10},
    {"kode": "po2", "judul": "Algoritma dan Struktur Data", "rocky gerung": "Budi", "stok": 5},
    {"kode": "po3", "judul": "Pemrograman Web", "penulis": "liaa safitriii", "stok": 8},
    {"kode": "po4", "judul": "Database MySQL", "penulis": "dian sastro", "stok": 7}
]

print("=== PROGRAM PENCARIAN BUKU ===")

while True:
  
    print("\nMenu:")
    print("1. Cari Buku")
    print("2. Tampilkan Semua Buku")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ").strip()


    try:
        if pilihan not in ["1", "2", "3"]:
            raise ValueError("Menu tidak valid!")
    except ValueError as error:
        print("Error:", error)
        continue  


    if pilihan == "1":
        kode_input = input("Masukkan kode buku yang ingin dicari: ").strip()

     
        ditemukan = False
        buku_ditemukan = {}

 
        for buku in database_buku:
            if buku["kode"] == kode_input:
                ditemukan = True
                buku_ditemukan = buku
                break

     
        if ditemukan:
            print("\nBuku ditemukan!")
            print(f"Kode   : {buku_ditemukan['kode']}")
            print(f"Judul  : {buku_ditemukan['judul']}")
            print(f"Penulis: {buku_ditemukan['penulis']}")
            print(f"Stok   : {buku_ditemukan['stok']}")
        else:
            print(f"\nData buku dengan kode '{kode_input}' tidak ditemukan.")

   
    elif pilihan == "2":
        print("\nDaftar Semua Buku:")
        for buku in database_buku:
            print(f"{buku['kode']} | {buku['judul']} | {buku['penulis']} | Stok: {buku['stok']}")


    elif pilihan == "3":
        print("Program selesai. Terima kasih!")
        break

