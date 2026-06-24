from baca import baca_data
import csv

def hapus_data():
    data = baca_data()
    id_cari = input("Masukkan ID: ")

    data_baru = []
    ketemu = False

    for d in data:
        if d["id"] == id_cari:
            print("Data ditemukan:", d)
            konfirmasi = input("Yakin hapus? (y/t): ")
            if konfirmasi == "y":
                ketemu = True
                continue
        data_baru.append(d)

    if not ketemu:
        print("Data tidak dihapus / tidak ditemukan")
        return

    with open("data.csv", mode="w", newline="") as file:
        fieldnames = ["id", "nama", "paket", "asrama"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data_baru)

    print("Data berhasil dihapus")