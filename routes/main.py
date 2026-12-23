from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import add_product_db, show_product_db, update_product_name_db, update_product_price_db, update_product_stock_plus_db, update_product_stock_overwritter_db, delete_product_db, search_product_db, topup_balance_db, get_db

app = FastAPI()


class Product(BaseModel):
    product_name: str
    product_price: int
    product_stock: int
@app.post("/api/v1/add-product")
def add_product(data: Product):
    # database
    conn = add_product_db()
    cur = conn.cursor()
    
    sql = """
        INSERT INTO product (
            product_name,
            price,
            stock
        ) VALUES (
            ?,
            ?,
            ?
        )
    """
    try:
        cur.execute(sql, (data.product_name, data.product_price, data.product_stock))
        conn.commit()
    except Exception as e:
        raise HTTPException (
            status_code = 500,
            detail = f"Gagal menyimpan produk {e}"
        )
    else:
        return {
            "message": "data berhasil di simpan ke database"
        }


@app.get("/api/v1/show-product")
def show_product():
    conn = show_product_db()
    cur = conn.cursor()

    sql = """
        SELECT *
        FROM product
    """
    try:
        cur.execute(sql)
    except Exception as e:
        print(e)
    else:
        hasil_list = []
        data = cur.fetchall()
        for i in data:
            hasil_list.append(dict(i))
            
        if not data:
            raise HTTPException(
                status_code = 404,
                detail = "Data di database masing kosong"
            )
            
        elif data:
            return hasil_list

            
class Product2(BaseModel):
    product_id: int
    product_name: str
@app.patch("/api/v1/update-product-name")
def update_product_name(data: Product2):
    conn = update_product_db()
    cur = conn.cursor()
    
    sql = """
        SELECT id
        FROM product
        WHERE id = ?
    """
    try:
        cur.execute(sql, (data.product_id,))
    except Exception as e:
        raise HTTPException(
            status_code = 400,
            detail = str(e)
        )
    else:
        end_data_db = None
        data_db = cur.fetchall()
        for o in data_db:
            end_data_db = o
        if end_data_db == None:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )
        elif end_data_db["id"] == data.product_id:
            sql_ex = """
                UPDATE product
                SET product_name = ?
                WHERE id = ?
            """
            try:
                cur.execute(sql_ex, (data.product_name, data.product_id))
                conn.commit()
            except Exception as e:
                raise HTTPException(
                    status_code = 400,
                    detail = str(e)
                )
            else:
                return {
                    "massage": "Data berhasil di simpan"
                }
        elif end_data_db["id"] != data.product_id:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )


class Product3(BaseModel):
    product_id: int
    product_price: int
@app.patch("/api/v1/update-product-price")
def update_product_price(data: Product3):
    conn = update_product_price_db()
    cur = conn.cursor()

    sql = """
        SELECT id 
        FROM product
        WHERE id = ?
    """
    try:
        cur.execute(sql, (data.product_id,))
    except Exception as e:
        raise HTTPException(
            status_code = 400,
            detail = str(e)
        )
    else:
        end_data_db = None
        data_db = cur.fetchall()
        for o in data_db:
            end_data_db = o
        if end_data_db == None:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )
            
        elif end_data_db["id"] == data.product_id:
            sql_ex = """
                UPDATE product
                SET price = ?
                WHERE id = ?
            """
            try:
                cur.execute(sql_ex, (data.product_price, data.product_id))
                conn.commit()
            except Exception as e:
                raise HTTPException(
                    status_code = 400,
                    detail = str(e)
                )
            else:
                return {
                    "massage": "Data berhasil di simpan"
                }
                
        elif end_data_db["id"] != data.product_id:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )


class Product4(BaseModel):
    product_id: int
    plus_stock: int
@app.patch("/api/v1/update-product-stock-plus")
def update_product_stock_plus(data: Product4):
    conn = update_product_stock_plus_db()
    cur = conn.cursor()
    
    sql = """
        SELECT id 
        FROM product
        WHERE id = ?
    """
    try:
        cur.execute(sql, (data.product_id,))
    except Exception as e:
        raise HTTPException(
            status_code = 400,
            detail = str(e)
        )
    else:
        end_data_db = None
        data_db = cur.fetchall()
        for o in data_db:
            end_data_db = o
        if end_data_db == None:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )
            
        elif end_data_db["id"] == data.product_id:
            sql_ex = """
                UPDATE product
                SET stock = stock + ?
                WHERE id = ?
            """
            try:
                cur.execute(sql_ex, (data.plus_stock, data.product_id))
                conn.commit()
            except Exception as e:
                raise HTTPException(
                    status_code = 400,
                    detail = str(e)
                )
            else:
                return {
                    "massage": "Data berhasil di simpan"
                }
                
        elif end_data_db["id"] != data.product_id:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )


class Product5(BaseModel):
    product_id: int
    plus_stock: int
@app.patch("/api/v1/update-product-stock-overwritter")
def update_product_stock_overwritter(data: Product5):
    conn = update_product_stock_overwritter_db()
    cur = conn.cursor()
    
    sql = """
        SELECT id 
        FROM product
        WHERE id = ?
    """
    try:
        cur.execute(sql, (data.product_id,))
    except Exception as e:
        raise HTTPException(
            status_code = 400,
            detail = str(e)
        )
    else:
        end_data_db = None
        data_db = cur.fetchall()
        for o in data_db:
            end_data_db = o
        if end_data_db == None:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )
            
        elif end_data_db["id"] == data.product_id:
            sql_ex = """
                UPDATE product
                SET stock = ?
                WHERE id = ?
            """
            try:
                cur.execute(sql_ex, (data.plus_stock, data.product_id))
                conn.commit()
            except Exception as e:
                raise HTTPException(
                    status_code = 400,
                    detail = str(e)
                )
            else:
                return {
                    "massage": "Data berhasil di simpan"
                }
                
        elif end_data_db["id"] != data.product_id:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )


class Product6(BaseModel):
    product_id: int
@app.delete("/api/v1/delete-product")
def delete_product(data: Product6):
    conn = delete_product_db()
    cur = conn.cursor()
    
    sql = """
        SELECT id 
        FROM product
        WHERE id = ?
    """
    try:
        cur.execute(sql, (data.product_id,))
    except Exception as e:
        raise HTTPException(
            status_code = 400,
            detail = str(e)
        )
    else:
        end_data_db = None
        data_db = cur.fetchall()
        for o in data_db:
            end_data_db = o
        if end_data_db == None:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )
            
        elif end_data_db["id"] == data.product_id:
            sql_ex = """
                DELETE FROM product
                WHERE id = ?
            """
            try:
                cur.execute(sql_ex, (data.product_id,))
                conn.commit()
            except Exception as e:
                raise HTTPException(
                    status_code = 400,
                    detail = str(e)
                )
            else:
                return {
                    "massage": "Data berhasil di hapus"
                }
                
        elif end_data_db["id"] != data.product_id:
            raise HTTPException(
                status_code = 404,
                detail = "Data dengan id tersebut tidak ada"
            )


@app.get("/api/v1/search-product/{product_name}")
def search_product_api(product_name: str):
    conn = search_product_db()
    # Pastikan conn.row_factory = sqlite3.Row sudah diset di dalam search_product_db()
    cur = conn.cursor()

    sql = """
        SELECT *
        FROM product
        WHERE product_name LIKE ?
    """
    try:
        # Perhatikan posisi koma di dalam kurung untuk membuat tuple 1 elemen
        cur.execute(sql, (f"%{product_name}%",))
        rows = cur.fetchall()
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Kesalahan database: {str(e)}"
        )
    finally:
        conn.close()

    end_data = [dict(i) for i in rows]

    # Cek apakah list kosong
    if not end_data:
        raise HTTPException(
            status_code=404,
            detail="Data dengan nama tersebut tidak tersedia",
        )

    return end_data


class Product7(BaseModel):
    nominal: int
@app.post("/api/v1/balance-topup")
def balance_topup(data: Product7):
    conn = topup_balance_db()
    cur = conn.cursor()
    
    sql = """
        UPDATE balances
        SET balance = balance + ?
        WHERE id = 2
    """
    try:
        cur.execute(sql, (data.nominal,))
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise HTTPException(
            status_code = 500,
            detail = str(e)
        )
    else:
        return {
            "messages": f"Top up nominal {data.nominal} Berhasil"
        }


@app.get("/api/v1/saldo")
def cek_saldo():
    conn = get_db()
    cur = conn.cursor()
    
    try:
        # Ambil data saldo (contoh: mengambil baris pertama / user id 1)
        cur.execute("SELECT balance FROM balances WHERE id = 2")
        row = cur.fetchone()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Data saldo tidak ditemukan di database")

    return dict(row)