angka = [65, 34, 10, 87, 88, 99]
print(f"data awal : {angka}")

n = len(angka)
print(f"jumlah data pada awal: {n}")

for i in range(n):
    for j in range(0, n - i - 1):
        if angka[j] > angka[j+1]:
            # proses tukar (swap)
            temp = angka[j]
            angka[j] = angka[j+1]
            angka[j+1] = temp

print(f"data sudah terurut : {angka}")