from baca import baca_data
import csv

def update_data():
    data = baca_data()
    id_cari = input("Masukkan ID: ")

    ketemu = False

    for d in data:
        if d["id"] == id_cari:
            d["nama"] = input("Nama baru: ")
            d["paket"] = input("Paket baru (silver/premium): ")
            d["asrama"] = input("Asrama (y/t): ")
            ketemu = True

    if not ketemu:
        print("Data tidak ditemukan")
        return

    with open("data.csv", mode="w", newline="") as file:
        fieldnames = ["id", "nama", "paket", "asrama"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print("Data berhasil diupdate")