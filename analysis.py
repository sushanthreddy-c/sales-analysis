import pandas as pd
import matplotlib.pyplot as plt
import random

# 🔹 Step 1: Generate Dataset
data = {
    "OrderID": list(range(1, 101)),
    "Category": [random.choice(["Electronics", "Clothing", "Groceries"]) for _ in range(100)],
    "Region": [random.choice(["North", "South", "East", "West"]) for _ in range(100)],
    "Sales": [random.randint(100, 1000) for _ in range(100)],
    "Month": [random.choice(["Jan", "Feb", "Mar", "Apr", "May", "Jun"]) for _ in range(100)]
}

df = pd.DataFrame(data)

# 🔹 Step 2: Save Dataset
df.to_csv("sales_data.csv", index=False)

print("\n📊 Dataset Preview:\n")
print(df.head())

# 🔹 Step 3: Analysis

# Total Sales
total_sales = df["Sales"].sum()
print("\n💰 Total Sales:", total_sales)

# Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()
print("\n📦 Sales by Category:\n", category_sales)

# Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()
print("\n🌍 Sales by Region:\n", region_sales)

# Monthly Sales
monthly_sales = df.groupby("Month")["Sales"].sum()
print("\n📅 Monthly Sales:\n", monthly_sales)

# 🔹 Step 4: Insights
top_category = category_sales.idxmax()
best_month = monthly_sales.idxmax()

print("\n🔥 Top Category:", top_category)
print("📈 Best Month:", best_month)

# 🔹 Step 5: Visualization

# Chart 1: Category Sales
plt.figure()
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.savefig("category_sales.png")
plt.close()

# Chart 2: Monthly Trend
plt.figure()
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("monthly_trend.png")
plt.close()

print("\n✅ Files created successfully:")
print(" - sales_data.csv")
print(" - category_sales.png")
print(" - monthly_trend.png")