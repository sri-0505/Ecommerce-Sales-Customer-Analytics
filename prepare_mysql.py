import pandas as pd
import csv

df = pd.read_csv("data/processed/superstore_fixed.csv")

columns = [
    "Row ID", "Order ID", "Order Date", "Ship Date",
    "Ship Mode", "Customer ID", "Customer Name",
    "Segment", "Country", "City", "State",
    "Postal Code", "Region", "Product ID",
    "Category", "Sub-Category", "Product Name",
    "Sales", "Quantity", "Discount", "Profit"
]

mysql_df = df[columns].copy()

mysql_df.columns = [
    "Row_ID", "Order_ID", "Order_Date", "Ship_Date",
    "Ship_Mode", "Customer_ID", "Customer_Name",
    "Segment", "Country", "City", "State",
    "Postal_Code", "Region", "Product_ID",
    "Category", "Sub_Category", "Product_Name",
    "Sales", "Quantity", "Discount", "Profit"
]

mysql_df.to_csv(
    "data/mysql_ready.csv",
    index=False,
    quoting=csv.QUOTE_ALL,
    encoding="utf-8"
)

print("Total records:", len(mysql_df))
print("Total columns:", len(mysql_df.columns))
print("File created: data/mysql_ready.csv")