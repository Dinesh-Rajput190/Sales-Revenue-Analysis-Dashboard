import pandas as pd
import matplotlib.pyplot as plt

# Load CSV data
df = pd.read_csv("sales_data.csv")

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

# KPIs
total_sales = df["Sales"].sum()
total_revenue = df["Revenue"].sum()
top_product = df.groupby("Product")["Sales"].sum().idxmax()

print("\n===== SALES DASHBOARD =====")
print("Total Sales:", total_sales)
print("Total Revenue:", total_revenue)
print("Top Selling Product:", top_product)

# Monthly Sales Trend Chart
monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(8,5))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.savefig("dashboard.png")
plt.show()

print("\nDashboard image saved as dashboard.png")