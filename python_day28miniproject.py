#Day 28 - Mini Project - Product Data Analysis
import sqlite3
#Database Connection
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

#1. View All Products
def view_products():
    cursor.execute("""SELECT * FROM products""")
    rows = cursor.fetchall()

    print("\n==== PRODUCT LIST ==== ")

    if rows:
        for row in rows:
            print(row)
    else:
        print("No Products Found!")

#2. Search by Name
def search_product():
    name = input("Enter Product Name: ").strip()

    cursor.execute(""" SELECT * FROM products
    WHERE product LIKE ?
    """, ("%" + name + "%"))

    rows = cursor.fetchall()
    if rows:
        print("\n ==== SEARCH PRODUCTS ==== ")

        for row in rows:
            print(row)

    else:
        print("Procut Not Found!")

#3. Sort By Price 
def sort_product():
    print("1. Low to High")
    print("2. High to Low")

    choice = input("Choose Option: ")

    if choice == "1":
        order = "ASC"

    elif choice == "2":
        order = "DESC"

    else:
        print("Invalid Choice!")
        return
    cursor.execute(f""" SELECT * FROM products
        ORDER BY price {order}
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

#4. Top 3 Expensive Products
def top_products():
    cursor.execute("""
SELECT * FROM products
ORDER BY price DESC
LIMIT 3""")

    rows = cursor.fetchall()
    for row in rows:
        print(row)

#5. Category Analysis
def category_analysis():
    cursor.execute("""
                SELECT 
                category,
                COUNT(*),
                SUM(quantity),
                AVG(price)
                FROM products

                GROUP BY category""")
    rows = cursor.fetchall()
    print("\n===== CATEGORY ANALYSIS ===== ")

    for row in rows:
        print("Category:", row[0])
        print("Product Count:", row[1])
        print("Toal Quantity:", row[2])
        print("Average Price:", row[3])

        print("-----------------------")

# 7. Low Stock Products
def low_stock_products():
    cursor.execute("""
            SELECT * FROM products
            WHERE quantity < 5
""")
    rows = cursor.fetchall()
    print("\n====== LOW STOCK PRODUCTS =====")
    if rows:
        for row in rows:
            print(row)
    else:
        print("No Low Stock Products!")


#6. Overall Report
def overall_report():
    cursor.execute("""
            SELECT 
            COUNT(*),
            SUM(quantity),
            AVG(price),
            MAX(price),
            MIN(price)
            FROM products

""")
    result = cursor.fetchone()

    print("\n======= OVERALL REPORT ======")
    print("Total Products:", result[0])
    print("Total Quantity:", result[1] or 0)
    print("Average Price:", result[2])
    print("Maximum Price:", result[3] or 0)
    print("Minimum Price:", result[4] or 0)

#Main Menu
while True:
    print("\n==== PRODUCT DATA ANALYSIS ===== ")
    print("1. View Products")
    print("2. Search Product")
    print("3. Sort by Price")
    print("4. Top 3 Expensive Products")
    print("5. Category Analysis")
    print("6. Overall Report")
    print("7. Low Stock Products")
    print("8. Exit")

    choice = input("Choose: ")

    if choice == "1":
        view_products()
    elif choice == "2":
        search_product()
    elif choice == "3":
        sort_product()
    elif choice == "4":
        top_products()
    elif choice == "5":
        category_analysis()
    elif choice == "6":
        overall_report()
    elif choice == "7":
        low_stock_products()
    elif choice == "8":
        print("Thank You!")
        conn.close()
        break
    else:
        print("Invalid Choice!")


    


    



    
