from daftar import tambah_data
from cari import tampilkan_data
from update import update_data
from hapus_data import hapus_data

while True:
    print("\n=== BIMBEL NADIYAH ===")
    print("1. Daftar Bimbel")
    print("2. Tampilkan Data")
    print("3. Update Data")
    print("4. Hapus Data")
    print("5. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        tambah_data()
    elif pilih == "2":
        tampilkan_data()
    elif pilih == "3":
        update_data()
    elif pilih == "4":
        hapus_data()
    elif pilih == "5":
        break
    else:
        print("Pilihan tidak valid")