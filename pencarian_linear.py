# binary search sederhana
deretan_angka = [10, 20, 30, 40, 50, 60]

target = 40

low = 0
high = len(deretan_angka) - 1
ditemukan = False
indeks_ketemu = -1

print(f"data : {deretan_angka}")
print(f"angka yang dicari : {target}")
print("_" * 30)

while low <= high:
    mid = (low + high) // 2
    nilai_tengah = deretan_angka[mid]

    print(f"cek indeks {mid} (nilai : {nilai_tengah})..")

    if nilai_tengah == target:
        ditemukan = True
        indeks_ketemu = mid
        break

    elif target > nilai_tengah:
        print(" ---> terlalu kecil. cari di sebelah kanan")
        low = mid + 1

    else:
        print(" ---> terlalu besar. cari di sebelah kiri")
        high = mid - 1

print("-" * 30)
if ditemukan:
    print(f"hasil: angka {target} ditemukan di indeks {indeks_ketemu}")
else:
    print(f"hasil: angka {target} tidak ditemukan")
