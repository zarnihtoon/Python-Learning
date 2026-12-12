#Day 30 - Final Project: Product Management
#Exercise 1
price = float(input("Price: "))
quantity =int(input("Quantity: "))

if price <= 0:
    print("Invalid Price!")
elif quantity < 0:
    print("Invalid Quantity!")
else:
    print("Valid Product!")

#Exercise 2
import sqlite3
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

#Category Search
def category_search():
    category = input("Enter Category: ")

    cursor.execute(""" SELECT * FROM products
        WHERE category LIKE ?

    """, ("%" + category + "%,"))
    rows = cursor.fetchall()

    for row in rows:
        print(row)

#Expensive Product
def expensive_product():
    cursor.execute("""
    SELECT * FROM products 
    ORDER BY price DESC
    LIMIT 1
    """)

    result = cursor.fetchone()
    if result:
        print(result)

    else:
        print("No Products Found!")

#Total Inventory Value
def total_inventory_value():
    cursor.execute("""
        SELECT SUM(price*quantity)
        FROM products
    """)

    result = cursor.fetchone()
    print("Total Inventory Value:", result[0] or 0)

#Error Handling
try:
    product_id = int(input("Enter Product ID: "))
except ValueError:
    print("Please Enter Numbers Only!")
