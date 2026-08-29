import pandas as pd
import matplotlib.pyplot as plt
import os

# ==============================
# 1. CREATE RESULT FOLDER
# ==============================

os.makedirs("result", exist_ok=True)

# ==============================
# 2. LOAD DATASET
# ==============================

file_path = "dataset/Online Retail.xlsx"

df = pd.read_excel(file_path)

print("\nDataset loaded successfully!")
print("Shape:", df.shape)

# ==============================
# 3. BASIC DATA INFORMATION
# ==============================

print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# ==============================
# 4. DATA CLEANING
# ==============================

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows where CustomerID is missing
df = df.dropna(subset=["CustomerID"])

# Remove cancelled transactions
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Remove invalid quantities and prices
df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]

print("\nAfter cleaning:")
print("Shape:", df.shape)

# ==============================
# 5. CREATE REVENUE COLUMN
# ==============================

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nTotal Revenue:")
print(round(df["Revenue"].sum(), 2))

# ==============================
# 6. TOP 10 PRODUCTS BY REVENUE
# ==============================

top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Revenue:")
print(top_products)

plt.figure(figsize=(10, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("result/top_10_products.png")
plt.close()

# ==============================
# 7. TOP 10 COUNTRIES BY REVENUE
# ==============================

top_countries = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Revenue:")
print(top_countries)

plt.figure(figsize=(10, 6))
top_countries.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("result/top_10_countries.png")
plt.close()

# ==============================
# 8. MONTHLY SALES ANALYSIS
# ==============================

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("result/monthly_sales.png")
plt.close()

# ==============================
# 9. SALES BY COUNTRY
# ==============================

country_sales = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)

print("\nHighest Revenue Country:")
print(country_sales.head(1))

# ==============================
# 10. SUMMARY
# ==============================

print("\n==============================")
print("RETAIL SALES ANALYSIS SUMMARY")
print("==============================")

print("Total Transactions:", len(df))
print("Total Revenue:", round(df["Revenue"].sum(), 2))
print("Number of Products:", df["Description"].nunique())
print("Number of Countries:", df["Country"].nunique())

print("\nAnalysis completed successfully!")
print("Charts saved in the 'result' folder.")