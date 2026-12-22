import requests
import json

def api(path):
    return "http://127.0.0.1:8000" + path




def main():
    while True:
        print("1. Tambah Product")
        print("2. Lihat Product")
        print("3. Ubah Product")
        print("4. Hapus Product")
        print("5. Cari Product")
        print("6. Top up Saldo")
        print("7. Tampilkan Saldo")
        print("8. History Transaksi")
        print("9. Exit")
        try:
            inp = int(input("Input : "))
        except ValueError:
            print("Input hanya angka")
        else:
            if inp > 9 or inp < 1:
                print("Masukan angka yang sesuai list")
            elif inp == 1:
                pass
            elif inp == 2:
                pass
            elif inp == 3:
                pass
            elif inp == 4:
                pass
            elif inp == 5:
                pass
            elif inp == 6:
                pass
            elif inp == 7:
                pass
            elif inp == 8:
                pass
            elif inp == 9:
                pass
