
semua_nilai = []

while True:
    print("\n=== MENU ===")
    print("1. Tambah Nilai")
    print("2. Tampilkan Semua Nilai")
    print("3. Hitung Rata-rata")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

 
    if pilihan == "1":
        try:
            nilai = int(input("Masukkan nilai: "))
            semua_nilai.append(nilai)
            print("Nilai berhasil ditambahkan!")
        except ValueError:
            print("Input harus berupa angka!")   
            continue


    elif pilihan == "2":
        if len(semua_nilai) == 0:
            print("Belum ada nilai.")
        else:
            print("Daftar nilai:", semua_nilai)

  
    elif pilihan == "3":
        try:
            rata = sum(semua_nilai) / len(semua_nilai)
            print("Rata-rata:", rata)
        except ZeroDivisionError:
            print("Error: Belum ada nilai yang dimasukkan!")   # sesuai tugas


    elif pilihan == "4":
        print("Program selesai.")
        break

    else:
        print("Menu tidak valid!")