import sqlite3
import json

PATH = "/sdcard/FILE_DATABASE/DATABASE_SHOP/databaseMain.sqlite"

def add_product_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def show_product_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def update_product_name_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def update_product_price_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def update_product_stock_plus_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def update_product_stock_overwritter_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def delete_product_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def search_product_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn


def topup_balance_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_db():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    return conn
    