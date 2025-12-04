import datetime

# =========================
# list database utama
# =========================
data_tabungan = []
id_target = 1
id_transaksi = 1

# =========================
# =========================
while True:
    print("\n=== APLIKASI TABUNGAN MULTI-TARGET ===")
    print("1. Tambah target")
    print("2. Lihat semua target")
    print("3. Pilih target untuk dikelola")
    print("4. Hapus target")
    print("5. Keluar")

    try:
        pilih = int(input("Pilih menu: "))
    except:
        print("Input harus angka!")
        continue

    # =========================
    # logika tambah target
    # =========================
    if pilih == 1:
        nama = input("Nama target tabungan: ")
        nominal_input = input("Target nominal: ").replace(".", "").replace(",", "")
        try:
            target_nominal = int(nominal_input)
        except:
            print("Nominal harus angka!")
            continue

        target_baru = {
            "id": id_target,
            "nama_target": nama,
            "target": target_nominal,
            "saldo": 0,
            "transaksi": []
        }
        data_tabungan.append(target_baru)
        id_target += 1
        print("Target berhasil ditambahkan!")

    # =========================
    # logika read/melihat isi target
    # =========================
    elif pilih == 2:
        if not data_tabungan:
            print("Belum ada target tabungan.")
        else:
            print("\nDAFTAR TARGET:")
            for t in data_tabungan:
                print(f"{t['id']}. {t['nama_target']} - Target: {t['target']} - Saldo: {t['saldo']}")

    # =========================
    # logkia mengengola target
    # =========================
    elif pilih == 3:
        if not data_tabungan:
            print("Belum ada target tabungan.")
            continue
        print("\nDAFTAR TARGET:")
        for t in data_tabungan:
            print(f"{t['id']}. {t['nama_target']} - Target: {t['target']} - Saldo: {t['saldo']}")

        try:
            pilih_id = int(input("Masukkan ID target: "))
        except:
            print("Harus angka!")
            continue

        target = None
        for t in data_tabungan:
            if t["id"] == pilih_id:
                target = t
                break
        if target is None:
            print("Target tidak ditemukan!")
            continue

        # =========================
        # =========================
        while True:
            print(f"\n--- Kelola Target: {target['nama_target']} ---")
            print("1. Setor")
            print("2. Tarik")
            print("3. Lihat saldo & progress")
            print("4. Lihat transaksi")
            print("5. Cari transaksi")
            print("6. Urutkan transaksi")
            print("7. Edit transaksi")
            print("8. Hapus transaksi")
            print("9. Kembali\n")

            try:
                pilih_target = int(input("Pilih menu: "))
            except:
                print("Harus angka!")
                continue
            
            
         # ========================= menu kelola target# =========================
            

            # ============ SETOR ============
            if pilih_target == 1:
                nominal_input = input("Nominal setor: ").replace(".", "").replace(",", "")
                try:
                    nominal = int(nominal_input)
                except:
                    print("Harus angka!")
                    continue
                target["saldo"] += nominal
                target["transaksi"].append({
                    "id": id_transaksi,
                    "tanggal": str(datetime.date.today()),
                    "jenis": "Setor",
                    "nominal": nominal,
                    "saldo": target["saldo"]
                })
                id_transaksi += 1
                print("Setor berhasil!")

            # ============ TARIK ============
            elif pilih_target == 2:
                nominal_input = input("Nominal tarik: ").replace(".", "").replace(",", "")
                try:
                    nominal = int(nominal_input)
                except:
                    print("Harus angka!")
                    continue
                if nominal > target["saldo"]:
                    print("Saldo tidak cukup!")
                    continue
                target["saldo"] -= nominal
                target["transaksi"].append({
                    "id": id_transaksi,
                    "tanggal": str(datetime.date.today()),
                    "jenis": "Tarik",
                    "nominal": nominal,
                    "saldo": target["saldo"]
                })
                id_transaksi += 1
                print("Tarik berhasil!")

            # ============ LIHAT SALDO ============
            elif pilih_target == 3:
                progress = (target["saldo"] / target["target"]) * 100
                print(f"Target: {target['nama_target']}")
                print(f"Saldo: {target['saldo']}")
                print(f"Progress: {progress:.2f}%")

            # ============ LIHAT TRANSAKSI ============
            elif pilih_target == 4:
                if not target["transaksi"]:
                    print("Belum ada transaksi.")
                else:
                    print("\nRIWAYAT TRANSAKSI:")
                    for tr in target["transaksi"]:
                        print(f"{tr['id']}. {tr['tanggal']} | {tr['jenis']} | {tr['nominal']} | Saldo: {tr['saldo']}")

            # ============ CARI TRANSAKSI ============
            elif pilih_target == 5:
                nominal_input = input("Cari berdasarkan nominal: ").replace(".", "").replace(",", "")
                try:
                    nominal_cari = int(nominal_input)
                except:
                    print("Harus angka!")
                    continue
                found = False
                for tr in target["transaksi"]:
                    if tr["nominal"] == nominal_cari:
                        print(tr)
                        found = True
                if not found:
                    print("Transaksi tidak ditemukan.")

            # ============ URUTKAN TRANSAKSI ============
            elif pilih_target == 6:
                n = len(target["transaksi"])
                for i in range(n):
                    for j in range(0, n-i-1):
                        if target["transaksi"][j]["nominal"] > target["transaksi"][j+1]["nominal"]:
                            target["transaksi"][j], target["transaksi"][j+1] = target["transaksi"][j+1], target["transaksi"][j]
                print("Transaksi berhasil diurutkan!")

            # ============ EDIT TRANSAKSI ============
            elif pilih_target == 7:
                if not target["transaksi"]:
                    print("Belum ada transaksi.")
                    continue
                try:
                    tr_id = int(input("Masukkan ID transaksi yang akan diedit: "))
                except:
                    print("Harus angka!")
                    continue
                for tr in target["transaksi"]:
                    if tr["id"] == tr_id:
                        print("1. Edit nominal")
                        print("2. Edit jenis")
                        nominal_input = None
                        try:
                            pilih_edit = int(input("Pilih: "))
                        except:
                            print("Harus angka!")
                            continue
                        if pilih_edit == 1:
                            nominal_input = input("Nominal baru: ").replace(".", "").replace(",", "")
                            try:
                                tr["nominal"] = int(nominal_input)
                            except:
                                print("Harus angka!")
                                continue
                            print("Nominal berhasil diperbarui.")
                        elif pilih_edit == 2:
                            tr["jenis"] = input("Jenis baru (Setor/Tarik): ")
                            print("Jenis berhasil diperbarui.")
                        break
                else:
                    print("Transaksi tidak ditemukan.")

            # ============ HAPUS TRANSAKSI ============
            elif pilih_target == 8:
                if not target["transaksi"]:
                    print("Belum ada transaksi.")
                    continue
                try:
                    tr_id = int(input("Masukkan ID transaksi yang akan dihapus: "))
                except:
                    print("Harus angka!")
                    continue
                for tr in target["transaksi"]:
                    if tr["id"] == tr_id:
                        target["transaksi"].remove(tr)
                        print("Transaksi berhasil dihapus.")
                        break
                else:
                    print("Transaksi tidak ditemukan.")

            # ============ KEMBALI ============
            elif pilih_target == 9:
                break

            else:
                print("Pilihan tidak valid.")

    # =========================
    # HAPUS TARGET
    # =========================
    elif pilih == 4:
        if not data_tabungan:
            print("Belum ada target tabungan.")
            continue
        for t in data_tabungan:
            print(f"{t['id']}. {t['nama_target']} - Target: {t['target']} - Saldo: {t['saldo']}")
        try:
            hapus_id = int(input("Masukkan ID target yang akan dihapus: "))
        except:
            print("Harus angka!")
            continue
        for t in data_tabungan:
            if t["id"] == hapus_id:
                data_tabungan.remove(t)
                print("Target berhasil dihapus.")
                break
        else:
            print("Target tidak ditemukan.")

    # =========================
    # KELUAR
    # =========================
    elif pilih == 5:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
