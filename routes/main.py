from fastapi import FastAPI
from pydantic import BaseModel
from database import add_product_db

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
        raise HTTPExcdption (
            status_code = 500,
            detail = f"Gagal menyimpan produk {e}"
        )
    else:
        return {
            "message": "data berhasil di simpan ke database"
        }