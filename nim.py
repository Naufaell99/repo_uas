# DATABASE (list)
database_nim = [
    "12550111917", "23110102", "23110103",
    "23110104", "23110105"
]

database_nama = [
    "naufal", "aziz", "lia",
    "fikri", "fadliwokeh"
]


print("=== PROGRAM PENCARIAN NIM MAHASISWA KELAS ALGORITMA ===")


while True:
    print("\nMenu Utama:")
    print("1. Cari NIM Mahasiswa")
    print("2. Tampilkan Semua Data")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ").strip()


    try:
        if pilihan not in ["1", "2", "3"]:
            raise ValueError("Menu tidak valid")
    except ValueError as error:
        print(f" Error:", error)
        continue

    
    if pilihan == "1":
        target = input("Masukkan NIM yang ingin dicari: ").strip()

      
        try:
            if not target.isdigit():
                raise ValueError("Format NIM harus berupa angka!")
        except ValueError as error:
            print(" Error:", error)
            continue

        print(f"\nMencari NIM {target} dalam database...")

        
        ditemukan = False
        indeks_ditemukan = -1

       
        for i in range(len(database_nim)):
            print(f"Menangani indeks {i} -> {database_nim[i]}")
            if database_nim[i] == target:
                ditemukan = True
                indeks_ditemukan = i
                break


        if ditemukan:
            print(f"\n NIM {target} ditemukan!")
            print(f"Nama Mahasiswa : {database_nama[indeks_ditemukan]}")
            print(f"Indeks         : {indeks_ditemukan}")
        else:
            print(f"\n NIM {target} tidak ditemukan dalam database.")

   
    elif pilihan == "2":
        print("\n Daftar Seluruh Mahasiswa:")
        for i in range(len(database_nim)):
            print(f"{i}. NIM: {database_nim[i]} | Nama: {database_nama[i]}")

   
    elif pilihan == "3":
        print("Program selesai. Terima kasih!")
        break

