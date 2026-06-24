from baca import baca_data
from config import generate_id, PAKET
import csv

def tambah_data():
    data = baca_data()

    nama = input("Nama: ")
    
    print("Pilih Paket:")
    print("1. Silver (8000000)")
    print("2. Premium (40000000)")
    pilih = input("Pilih: ")

    if pilih == "1":
        paket = "silver"
    elif pilih == "2":
        paket = "premium"
    else:
        print("Paket tidak valid")
        return

    asrama = input("Asrama (y/t): ")

    id_baru = generate_id(data)

    with open("data.csv", mode="a", newline="") as file:
        fieldnames = ["id", "nama", "paket", "asrama"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow({
            "id": id_baru,
            "nama": nama,
            "paket": paket,
            "asrama": asrama
        })

    print("Data berhasil ditambahkan!")