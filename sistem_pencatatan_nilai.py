daftar_nilai = []

while True:
    print("\n=== SISTEM PENILAIAN ===")
    print("1. Input Nilai")
    print("2. Lihat Nilai")
    print("3. Rata-rata Nilai")
    print("4. Keluar")

    menu = input("Pilih menu: ")

    if menu == "1":
        try:
            angka = int(input("Masukkan nilai (angka): "))
            daftar_nilai.append(angka)
            print("Nilai berhasil disimpan!")
        except ValueError:
            print("Error: Input harus berupa angka!")
            continue

  
    elif menu == "2":
        if len(daftar_nilai) == 0:
            print("Belum ada nilai yang tercatat.")
        else:
            print("Daftar nilai:", daftar_nilai)

 
    elif menu == "3":
        try:
            hasil = sum(daftar_nilai) / len(daftar_nilai)
            print("Rata-rata nilai adalah:", hasil)
        except ZeroDivisionError:
            print("Error: Belum ada nilai yang dimasukkan!")


    elif menu == "4":
        print("Program dihentikan.")
        break

    else:
        print("Menu tidak tersedia!")
