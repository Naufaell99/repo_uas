# program sederhana linear search
# pencarian linear pada sebuah list

data_angka = [12, 45, 7, 22, 16, 88, 1]
target = 19

ditemukan = False
indeks_ditemukan = -1

# perulangan untuk mencari target 
print(f"mencari angka {target} dalam data: {data_angka}")

for i in range(len(data_angka)):
    print(f"mengecek indeks {i} -> {data_angka[i]}")
    if data_angka[i] == target:
        ditemukan = True
        indeks_ditemukan = i
        break

if ditemukan:
    print(f"\nHasil : angka {target} ditemukan di indeks {indeks_ditemukan}")
else:
    print(f"\nHasil : angka {target} tidak ditemukan dalam data")
