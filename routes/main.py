from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import add_product_db, show_product_db, update_product_name_db, update_product_price_db, update_product_stock_plus_db, update_product_stock_overwritter_db, delete_product_db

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
            detail = e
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
                    detail = e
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
            detail = e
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
                    detail = e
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
            detail = e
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
                    detail = e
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
            detail = e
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
                    detail = e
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
            detail = e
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
                    detail = e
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