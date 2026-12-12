#Day  27 - Python Data with SQLite
#Database is a place to store data systematically
import sqlite3
conn = sqlite3.connect("sales.db")
print("Database Created Successfully!")

#Creating Table
import sqlite3
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    product_id INTEGER PRIMARY KEY,
    product TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity INTEGER,
    price REAL
    )""")
conn.commit()
print("Table Created Successfull!")

import sqlite3
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()
cursor.execute("""
    INSERT INTO products
    (product_id, product, category, quantity, price)
    VALUES (?, ?, ?, ?, ?)
""", (103, "Laptop", "Electronics", 5, 800))

conn.commit()

print("Product Added Successfully!")

cursor.execute("SELECT * FROM products")
rows = cursor.fetchall()
for row in rows:
    print(row)