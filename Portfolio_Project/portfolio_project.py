import pandas as pd
import matplotlib.pyplot as plt
import glob

# 1️⃣ Load & Combine Multiple CSV files
file_list = glob.glob("C:\\Python314\\Portfolio_Project\\sales_*.csv")
all_data = pd.concat([pd.read_csv(file) for file in file_list])

# 2️⃣ Advanced Data Cleaning
all_data = all_data.drop_duplicates()
all_data["sales"] = pd.to_numeric(all_data["sales"].fillna(0), errors='coerce')
all_data["date"] = pd.to_datetime(all_data["date"], errors='coerce')
all_data = all_data[all_data["sales"] >= 0]

# 3️⃣ Merge with Lookup (VLOOKUP)
targets = pd.read_csv("C:\\Python314\\Portfolio_Project\\targets.csv")
df_merged = pd.merge(all_data, targets, on="product", how="left")

# 4️⃣ KPI Summary
product_summary = df_merged.groupby("product")["sales"].sum().reset_index()
category_summary = df_merged.groupby("category")["sales"].sum().reset_index()
top_product = product_summary.loc[product_summary["sales"].idxmax()]

print("Top Product:", top_product["product"], "with sales:", top_product["sales"])

# 5️⃣ Visualization
plt.figure(figsize=(6,4))
plt.bar(product_summary["product"], product_summary["sales"], color='skyblue')
plt.title("Total Sales per Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

plt.figure(figsize=(6,6))
plt.pie(category_summary["sales"], labels=category_summary["category"], autopct='%1.1f%%')
plt.title("Sales Distribution by Category")
plt.show()

# 6️⃣ Export Final Report
with pd.ExcelWriter("Portfolio_Report.xlsx") as writer:
    product_summary.to_excel(writer, sheet_name="Product_Summary", index=False)
    category_summary.to_excel(writer, sheet_name="Category_Summary", index=False)

print("Portfolio_Report.xlsx generated successfully!")
