#Day 28 - Advanced SQLite & SQL Quaries
#finding limits with WHERE
#finding text with LIKE
#arranging data with ORDER BY
#GROUP BY
#1. finding with WHERE
import sqlite3
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()
cursor.execute(
    """ 
        SELECT * FROM products 
        WHERE quantity > 10

"""
)
rows = cursor.fetchall()
for row in rows:
    print(row)

#finding limits with WHERE
cursor.execute("""
SELECT * FROM products
WHERE product LIKE '%Laptop%' """)
rows = cursor.fetchall()
for row in rows:
    print(rows)

#LIKE - Search by Text
cursor.execute(
    """SELECT * FROM products
    ORDER BY price DESC
"""

)
rows = cursor.fetchall()
for row in rows:
    print(row)

#LIMIT - Limit Results
cursor.execute(
    """SELECT * FROM products
    LIMIT 1
"""
)
rows = cursor.fetchall()
for row in rows:
    print(row)

#Combination of LIMIt & ORDER BY
cursor.execute(
    """SELECT * FROM products
    ORDER BY price ASC
 """
)
rows = cursor.fetchall()
for row in rows:
    print(row)

#Aggregate Function - Calculating Data
import sqlite3
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()
cursor.execute("""
    SELECT SUM(quantity) FROM products
""")

result = cursor.fetchone()
print("Total Quantity:", result[0])

cursor.execute("""
SELECT AVG(price) FROM products

""")
rows = cursor.fetchone()
for row in rows:
    print("Average is ", row)

cursor.execute("""
    SELECT MAX(price) FROM products

""")

rows = cursor.fetchall()
for row in rows:
    print("Highest Price is ",row)

cursor.execute("""
    SELECT MIN(price) FROM products
""")
row = cursor.fetchall()
for row in rows:
    print("Minimum Price is", row[0])

cursor.execute("""
    SELECT category, SUM(quantity)
    FROM products
    GROUP BY price

""")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("""
    SELECT category, AVG(price)
    FROM products
    GROUP BY category

""")

row = cursor.fetchall()
for row in rows:
    print(row[0])