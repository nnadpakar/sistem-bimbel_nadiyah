from baca import baca_data

def tampilkan_data():
    data = baca_data()

    if not data:
        print("Data kosong")
        return

    print("\n=== DATA SISWA ===")
    for d in data:
        print(f"ID: {d['id']}")
        print(f"Nama: {d['nama']}")
        print(f"Paket: {d['paket']}")
        print(f"Asrama: {d['asrama']}")
        print("-" * 20)