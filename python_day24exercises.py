#Exercise 1 - Calculate Average
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("sales.csv")
average_price = df["Price"].mean()
print("Average Price:", average_price)
average_quantity = df["Quantity"].mean()
print("Average Quantity:", average_quantity)

#Exercise 2
df["Total_Sales"] = df["Price"] * df["Quantity"]
result = df[df["Total_Sales"] > 1000]
print(result)

#Exercise 3
category_quantity = df.groupby("Category")["Quantity"].sum()
print(category_quantity)

#Exercise 4
top_3 = df.nlargest(3, "Total_Sales")
print(top_3)

#Exercise 5 - Adding New Column
df["Discount_Price"] = df["Total_Sales"] * 0.9
print(df[["Product", "Total_Sales", "Discount_Price"]])
print(df)


