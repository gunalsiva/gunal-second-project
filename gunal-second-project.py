
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import glob
import os

# 1. Load Sales Dataset
files = glob.glob("sales_data/*.csv")

if not files:
    print("No CSV files found!")
    exit()

dataframes = []

for file in files:
    df = pd.read_csv(file)
    dataframes.append(df)

sales = pd.concat(dataframes, ignore_index=True)

print("\n----- ORIGINAL DATA -----")
print(sales.head())

# 2. Data Cleaning
sales.columns = sales.columns.str.strip()

sales.drop_duplicates(inplace=True)

sales["Order Date"] = pd.to_datetime(
    sales["Order Date"], errors="coerce"
)

sales["Quantity"] = pd.to_numeric(
    sales["Quantity"], errors="coerce"
)

sales["Price"] = pd.to_numeric(
    sales["Price"], errors="coerce"
)

sales.dropna(
    subset=["Order Date", "Product", "City",
            "Quantity", "Price"],
    inplace=True
)

# 3. Calculate Total Sales
sales["Total Sales"] = (
    sales["Quantity"] * sales["Price"]
)

print("\n----- CLEANED DATA -----")
print(sales.head())

# 4. Monthly Sales Analysis
sales["Month"] = sales["Order Date"].dt.to_period("M")

monthly_sales = sales.groupby(
    "Month"
)["Total Sales"].sum()

print("\n----- MONTHLY SALES -----")
print(monthly_sales)

# 5. Top Selling Products
product_sales = sales.groupby(
    "Product"
)["Quantity"].sum().sort_values(ascending=False)

print("\n----- TOP SELLING PRODUCTS -----")
print(product_sales)

# 6. City Wise Sales
city_sales = sales.groupby(
    "City"
)["Total Sales"].sum().sort_values(ascending=False)

print("\n----- CITY WISE SALES -----")
print(city_sales)

# 7. Total Revenue
total_revenue = sales["Total Sales"].sum()

print("\nTotal Revenue: Rs.", total_revenue)

# 8. Monthly Sales Chart
monthly_sales.plot(kind="bar", figsize=(9, 5))
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 9. Product Sales Chart
product_sales.plot(kind="bar", color="green")
plt.title("Top Selling Products")
plt.xlabel("Products")
plt.ylabel("Quantity Sold")
plt.tight_layout()
plt.show()

# 10. City Sales Chart
city_sales.plot(kind="bar", color="orange")
plt.title("City Wise Sales Analysis")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 11. Save Cleaned Dataset
sales.to_csv("cleaned_sales_data.csv", index=False)

print("\nProject Completed Successfully!")
print("Cleaned dataset saved successfully!")
