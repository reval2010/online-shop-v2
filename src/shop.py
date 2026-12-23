import requests
import json
from datetime import datetime as date
import re

PATH_HISTORY = "/storage/emulated/0/PROJECT/python/TOKO_ONLINE_SIMPLE/history/his.json"

def api(path):
    return "http://127.0.0.1:8000" + path



def add_product():
    while True:
        try:
            name = input("Product Name : ")
            price = int(input("Product Price : "))
            stock = int(input("Product Stock : "))
        except ValueError:
            print("Masukan input yang benar")
        else:
            if name.isdigit():
                print("Input product nama tidak boleh angka")
            elif len(name) == 1:
                print("masukan nama produk yang benar")
            else:
                # database
                data = {
                    "product_name": name,
                    "product_price": price,
                    "product_stock": stock
                }
                try:
                    res = requests.post(api("/api/v1/add-product"), json=data, timeout=10)
                except requests.exceptions.HTTPError as err_http:
                    print(f"HTTP Error: {err_http}")
                except requests.exceptions.ConnectionError:
                    print("Connection Error: Gagal terhubung ke server.")
                except requests.exceptions.RequestException as err:
                    print(f"Error Request Lainnya: {err}")
                except ValueError:
                    print("Error: Respons dari server bukan JSON yang valid.")
                else:
                    data = res.json()
                    print(res.status_code)
                    print(data)
                    
                    # history 
                    time = date.now()
                    time_str = str(time)
                    his = {
                        "status_code": res.status_code,
                        "method": "post",
                        "product_name": name,
                        "product_price": price,
                        "product_stock": stock,
                        "time": time_str
                    }
                    his_str = str(his)
                    try:
                        with open(PATH_HISTORY, 'a') as file:
                            json.dump(his, file, indent=4)
                    except Exception as e:
                        print(e)
                    break

def show_product():
    try:
        res = requests.get(api("/api/v1/show-product"), timeout=10)
    except Exception as e:
        print(e)
    else:
        data = res.json()
        print(json.dumps(data, indent=4))

def update_product():
    def name_up():
        while True:
            try:
                product_id = int(input("Id : "))
                product_name = input("Name New : ")
            except ValueError:
                print("Input hanya angka")
            else:
                if product_name == "" or product_name == None:
                    print("Masukan input yang benar")
                elif product_name.isdigit():
                    print("Nama tidak boleh berupa angka")
                elif product_id < 1:
                    print("Id tidak boleh kurang dari 1")
                elif re.fullmatch(r"[A-Za-z ]+", product_name):
                    data = {
                        "product_id": product_id,
                        "product_name": product_name
                    }
                    try:
                        res = requests.patch(api("/api/v1/update-product-name"), json=data, timeout=10)
                    except Exception as e:
                        print(e)
                    else:
                        data = res.json()
                        print(res.status_code)
                        print(data)

                        # history
                        time = date.now()
                        time_str = str(time)
                        d = {
                                "status_code": res.status_code,
                                "method": "patch",
                                "name_update": product_name,
                                "time": time_str
                            }
                        try:
                            with open(PATH_HISTORY, 'a') as file:
                                json.dump(d, file, indent=4)
                        except Exception as e:
                            print(e)
                else:
                    print("Ada simbol aneh yanf dilarang sistem")


    def price_up():
        while True:
            try:
                product_id = int(input("Product Id : "))
                product_price = int(input("Price New : "))
            except ValueError:
                print("Input hanya angka")
            else:
                price_str = str(product_price)
                if len(price_str) == 1:
                    print("Masukan price yang benar")
                elif product_id < 1:
                    print("Masukan id yang benar")
                else:
                    dat = {
                        "product_id": product_id,
                        "product_price": product_price
                    }
                    try:
                        res = requests.patch(api("/api/v1/update-product-price"), json=dat, timeout=10)
                    except Exception as e:
                        print(e)
                    else:
                        data = res.json()
                        print(res.status_code)
                        print(data)

                    # History
                        time = date.now()
                        time_str = str(time)
                        d = {
                                "status_code": res.status_code,
                                "method": "patch",
                                "price_update": product_price,
                                "time": time_str
                            }
                        try:
                            with open(PATH_HISTORY, 'a') as file:
                                json.dump(d, file, indent=4)
                        except Exception as e:
                            print(e)
    

    def stock_up():
        def update_tambah():
            while True:
                try:
                    product_id = int(input("Product Id : "))
                    plus = int(input("Nominal Tambah : "))
                except ValueError:
                    print("Masukan input yang benar")
                else:
                    if product_id < 1:
                        print("Masukan id yang benar")
                    elif plus <= 0:
                        print("Masukan input yang benar")
                    else:
                        dat = {
                            "product_id": product_id,
                            "plus_stock": plus
                        }
                        try:
                            res = requests.patch(api("/api/v1/update-product-stock-plus"), json=dat, timeout=10)
                        except Exception as e:
                            print(e)
                        else:
                            data = res.json()
                            print(res.status_code)
                            print(data)

                    # History
                        time = date.now()
                        time_str = str(time)
                        d = {
                                "status_code": res.status_code,
                                "method": "patch",
                                "micro_method": "plus",
                                "stock_update": plus,
                                "time": time_str
                            }
                        try:
                            with open(PATH_HISTORY, 'a') as file:
                                json.dump(d, file, indent=4)
                        except Exception as e:
                            print(e)


        def update_timpa():
            while True:
                try:
                    product_id = int(input("Product Id : "))
                    plus = int(input("Nominal Timpa : "))
                except ValueError:
                    print("Masukan input yang benar")
                else:
                    if product_id < 1:
                        print("Masukan id yang benar")
                    elif plus <= 0:
                        print("Masukan input yang benar")
                    else:
                        dat = {
                            "product_id": product_id,
                            "plus_stock": plus
                        }
                        try:
                            res = requests.patch(api("/api/v1/update-product-stock-overwritter"), json=dat, timeout=10)
                        except Exception as e:
                            print(e)
                        else:
                            data = res.json()
                            print(res.status_code)
                            print(data)

                    # History
                        time = date.now()
                        time_str = str(time)
                        d = {
                                "status_code": res.status_code,
                                "method": "patch",
                                "micro_method": "overwritter",
                                "stock_update": plus,
                                "time": time_str
                            }
                        try:
                            with open(PATH_HISTORY, 'a') as file:
                                json.dump(d, file, indent=4)
                        except Exception as e:
                            print(e)
            
            
        while True: # Anjay
            print("1. Update Tambah")
            print("2. Update Full")
            try:
                inpt = int(input(">># "))
            except ValueError:
                print("input hanya angka")
            else:
                if inpt > 2 or inpt < 1:
                    print("Masukan input yang benar")
                elif inpt == 1:
                    update_tambah()
                elif inpt == 2:
                    update_timpa()




    stock_up()

def delete_product():
    while True:
        try:
            product_id = int(input("Id : "))
        except ValueError:
            print("Masukan input yang benar")
        else:
            if product_id < 1:
                print("Masukan id yang benar")
            else:
                try:
                    dt = {
                        "product_id": product_id
                    }
                    res = requests.delete(api("/api/v1/delete-product"), json=dt, timeout=10)
                except Exception as e:
                    print(e)
                else:
                    data = res.json()
                    print(res.status_code)
                    print(data)

                    # History
                    time = date.now()
                    time_str = str(time)
                    d = {
                            "status_code": res.status_code,
                            "method": "delete",
                            "id": id,
                            "time": time_str
                        }
                    try:
                        with open(PATH_HISTORY, 'a') as file:
                            json.dump(d, file, indent=4)
                    except Exception as e:
                        print(e)

def search_product():
    while True:
        product_name = input("Name Product : ").strip()

        if product_name.isdigit():
            print("Input hanya huruf bukan angka")
        elif not re.fullmatch(r"[A-Za-z ]+", product_name):
            print("Input tidak boleh mengandung karakter atau simbol aneh")
        elif len(product_name) <= 1:
            print("Masukan nama yang benar")
        else:
            try:
                res = requests.get(api(f"/api/v1/search-product/{product_name}"), timeout=10)
                data = res.json()

                if res.status_code == 200:
                    print("\n[SUKSES - 200] Data ditemukan:")
                    for item in data:
                        print(json.dumps(item, indent=4))  # Print per baris produk
                elif res.status_code == 404:
                    print(f"\n[NOT FOUND - 404] {data.get('detail')}")
                else:
                    print(f"\n[ERROR - {res.status_code}] {data}")
                

            except Exception as e:
                print("Gagal terhubung ke server:", e)
                
def balance_topup():
    while True:
        try:
            nom = int(input("Nominal : "))
        except ValueError:
            print("Masukan input yanf benar")
        else:
            nom_str = str(nom)
            if len(nom_str) < 3:
                print("Minimal nominal adalah Rp. 100")
            else:
                dt = {
                    "nominal": nom
                }
                try:
                    res = requests.post(api("/api/v1/balance-topup"), json=dt, timeout=10)
                except Exception as e:
                    print(e)
                else:
                    data = res.json()
                    print(res.status_code)
                    print(data)

                    # History
                    time = date.now()
                    time_str = str(time)
                    d = {
                            "status_code": res.status_code,
                            "method": "post",
                            "nominal": nom,
                            "time": time_str
                        }
                    try:
                        with open(PATH_HISTORY, 'a') as file:
                            json.dump(d, file, indent=4)
                    except Exception as e:
                        print(e) # Kopet

def tampilkan_saldo():
    try:
        res = requests.get(api("/api/v1/saldo"), timeout=10)
    except Exception as e:
        print("Gagal terhubung ke server:", e)
    else:
        data = res.json()

        if res.status_code == 200:
            # Format angka dengan pemisah ribuan (contoh: Rp 150.000)
            saldo_format = f"Rp. {data['balance']}"
            print(f"Saldo : {saldo_format}")
        elif res.status_code == 404:
            print(f"[404] {data.get('detail')}")
        else:
            print(f"[ERROR {res.status_code}] {data}")

def show_history():
    try:
        with open(PATH_HISTORY, "r", encoding="utf-8") as f:
            isi_teks = f.read().strip()
    
        if not isi_teks:
            print("History Kosong")
        else:
            decoder = json.JSONDecoder()
            pos = 0
            semua_data = []
    
            # Parsing satu per satu setiap blok {...} yang menempel
            while pos < len(isi_teks):
                # Lewati spasi atau enter di antara }{
                while pos < len(isi_teks) and isi_teks[pos].isspace():
                    pos += 1
                if pos >= len(isi_teks):
                    break
    
                obj, pos = decoder.raw_decode(isi_teks, pos)
                semua_data.append(obj)
    
            # Print satu per satu ke bawah tanpa kurung siku list (atau gunakan json.dumps(semua_data, indent=4))
            for item in semua_data:
                print(json.dumps(item, indent=4, ensure_ascii=False))
    
    except FileNotFoundError:
        print("File tidak ditemukan.")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")



def main():
    while True:
        print("1. Tambah Product") # His
        print("2. Lihat Product")
        print("3. Ubah Product") # His
        print("4. Hapus Product") # His
        print("5. Cari Product")
        print("6. Top up Saldo") # His
        print("7. Tampilkan Saldo")
        print("8. History Activity")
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
