#updated day 25 Sales Management System
import pandas as pd
df = pd.read_csv("sales.csv")

def get_positive_integer(message):
    while True:
        try:
            number = int(input(message))

            if number > 0:
                return number

            else:
                print("Please Enter a Number Greater Than 0!")
        except ValueError:
            print("Please Enter Numbers Only!")
        
        
def get_positive_float(message):
    while True:
        try:
            number = float(input(message))

            if number > 0:
                return number
            else:
                print("Please Enter a Number Greater Than 0!")
        except ValueError:
            print("Please Enter Valid Numbers")
# ================================
# 2. VIEW SALES
# ================================
def view_sales():
    print("\n ==== SALES LIST ==== ")
    if df.empty:
        print("No Products Available!")
    else:
        print(df)

# ================================
# 3. ADD PRODUCT
# ================================

def add_product():
    global df

    product_id = get_positive_integer("Enter Product ID: ")

    if product_id in df["Product_ID"].values:
        print("Product ID Already Exists!")
        return 
    product = input("Enter Product Name: ").strip()
    category = input("Enter Category: ").strip

    quantity = get_positive_integer("Enter Quantity: ")
    price = get_positive_float("Enter Price: ")

    new_product = pd.DataFrame([ { 
        "Product_ID:" : product_id,
        "Product:":product,
        "Category:" : category,
        "Quntity": quantity,
        "Price": price
    }])

    df = pd.concat([df, new_product], ignore_index=True)
        

    df.to_csv("sales.csv", index=False)

    print("Product Added Successfully !")

# ==================
# 4. SEARCH PRODUCT
# ==================

def search_product():
    product_id = get_positive_integer("Enter Product ID: ")

    result = df[df["Product_ID"] == product_id]
    if not result.empty:
        print("\n === SEARCH RESULT === ")
        print(result)
    else:
        print("Product Not Found!")

# ======================
# 5. UPDATE PRODUCT
# ======================
def update_product():
    global df
    product_id = get_positive_integer("Enter Product ID: ")
    if product_id in df["Product_ID"].value:
        print("\n1.Update Quantity")
        print("2. Update Price")

        choice = input("Choose Option: ")

        if choice == 1:
            new_quantity = get_positive_integer( 
                "Enter New Quantity: "
            )
            df.loc[
                df["Product_ID"] == product_id,
                "Quantity"
            ] = new_quantity
        elif choice == 2:
            new_price = get_positive_float(
                "Enter New Price: "
            )
            df.loc[
                df["Product_ID"] == product_id,
                "Price"
            ]
        else:
            print("Invalid Choice!")
            return
        df.to_csv("sales.csv", index=False)
        print("Product Updated Successfully!")
    else:
        print("Product Not Found!")

# ===================
# 6. DELETE PRODUCT
# ===================
def delete_product():
    global df
    product_id = get_positive_integer("Enter Product ID: ")
    if product_id in df["Product_ID"].values:
        df = df[df["Product_ID"] != product_id]

        df.to_csv("sales.csv", index=False)

        print("Product Deleted Successfully!")

    else:
        print("Product Not Found!")

# =================== 
# 7. SALES REPORT
# ===================
def sales_report():
    if df.empty:
        print("No Sale Data Available!")
        return 
    report = df.copy()
    report["Total_Sales"] = ( 
        report["Quantity"] * report["Price"]
    )
    print("\n========== SALES REPORT ============")
    print("Total Revenue:", report["Total_Sales"].sum())
    print("Total Products:",len(report))
    print("Toal Quantity:", report["Quantity"].sum())


    #Highest Revenue Product
    top_product = report.loc[
        report["Total_Sales"].idxmax()
    ]
    print("Highest Revenue Product: ",
    top_product["Product"]
    )
    print("Highest Revenue:",
          top_product["Total_Sales"])
    #Product Revenue Ranking 
    print("\n==== PRODUCT REVENUE ===== ")
    ranking = report.sort_values(
        by="Total_Sales",
        ascending=False
    )
    print(ranking[["Product","Total_Sales"]])

    #Save Report
    report.to_csv("sales_reporrt.csv", index=False)

    print("\nReport Saved Successfully!")

# ==================
# 8. MAIN MENU
# =================
while True:
    print("\n======= SALES MANAGEMENT SYSTEM ===========")
    print("1. View Sales")
    print("2. Add Product")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Sales Product")
    print("7. Exit")

    choice = input("Choose Option: ").strip()
    if choice == "1":
        view_sales()
    elif choice == "2":
        add_product
    elif choice == "3":
        search_product()
    elif choice == "4":
        update_product()
    elif choice == "5":
        delete_product()
    elif choice == "6":
        sales_report()
    elif choice == "7":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!Please choose 1-7")