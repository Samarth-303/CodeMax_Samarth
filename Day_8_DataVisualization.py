import pandas as pd
import matplotlib.pyplot as plt
import os

# --------------------------------------
# Load Dataset
# --------------------------------------

df = pd.read_csv("retail_sales_dataset.csv")

# Create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)

# --------------------------------------
# BAR CHART
# Category-wise Total Sales
# --------------------------------------

category_sales = df.groupby("Category")["Total_Sales"].sum()

plt.figure(figsize=(8,5))
plt.bar(category_sales.index, category_sales.values)
plt.title("Category-wise Total Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("charts/bar_chart.png")
plt.show()

# --------------------------------------
# LINE CHART
# Monthly Sales Trend
# --------------------------------------

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

monthly_sales = (
    df.groupby(df["Order_Date"].dt.month)["Total_Sales"]
    .sum()
)

plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(range(1,13))
plt.grid(True)

plt.tight_layout()

plt.savefig("charts/line_chart.png")
plt.show()

# --------------------------------------
# PIE CHART
# Payment Method Distribution
# --------------------------------------

payment = df["Payment_Method"].value_counts()

plt.figure(figsize=(7,7))
plt.pie(
    payment.values,
    labels=payment.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Payment Method Distribution")

plt.savefig("charts/pie_chart.png")
plt.show()

print("\nCharts created successfully!")
print("Saved inside 'charts' folder.")