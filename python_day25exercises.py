#Exercises
import pandas as pd
df = pd.read_csv("sales.csv")
def search_by_name():
    name = input("Enter Product Name: ")

    result = df[ 
        df["Product"].str.lower() == name.lower()
    ]
    if not result.empty:
        print(result)
    else:
        print("Product Not Found!")

search_by_name()

import pandas as pd
df = pd.read_csv("sales.csv")
def update_price():
    global df

    product_id = int(input("Enter Product ID: "))
    if product_id in df["Product_ID"].values:
        new_price = float(input("Enter New Price: "))

        df.loc[ 
            df["Product_ID"] == product_id,
            "Price"
        ] = new_price

        df.to_csv("sales.csv", index=False)

        print("Price Updated!")

    else:
        print("Product Not Found!")

update_price()
print(df)

low_stock = df[df["Quantity"] < 10]
print(low_stock)

import pandas as pd

df = pd.read_csv("sales.csv")

def filter_category():
    category = input("Enter Category : ")

    result = df[ 
        df["Cateogory"].str.lower() == category.lower()
    ]

report = df.copy()

report["Total_Sales"] = (
    report["Quantity"] * report["Price"]
)

top_product = report.loc[
    report["Total_Sales"].idxmax()
]

print("Highest Revenue Product:", top_product["Product"])
print("Revenue:", top_product["Total_Sales"])