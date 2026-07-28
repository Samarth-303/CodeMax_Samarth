import pandas as pd

# Load Dataset
df = pd.read_csv("retail_sales_dataset.csv")

print("=" * 60)
print("RETAIL SALES DATA ANALYSIS")
print("=" * 60)

# --------------------------------------------------
# Basic Dataset Information
# --------------------------------------------------

print("\nTotal Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

# --------------------------------------------------
# Total Values
# --------------------------------------------------

print("\n========== TOTAL VALUES ==========")

print("Total Sales      : ₹{:,.2f}".format(df["Total_Sales"].sum()))
print("Total Profit     : ₹{:,.2f}".format(df["Profit"].sum()))
print("Total Quantity Sold :", df["Quantity"].sum())

# --------------------------------------------------
# Average Values
# --------------------------------------------------

print("\n========== AVERAGE VALUES ==========")

print("Average Sales    : ₹{:,.2f}".format(df["Total_Sales"].mean()))
print("Average Profit   : ₹{:,.2f}".format(df["Profit"].mean()))
print("Average Quantity :", round(df["Quantity"].mean(),2))

# --------------------------------------------------
# Maximum Values
# --------------------------------------------------

print("\n========== MAXIMUM VALUES ==========")

print("Highest Sale     : ₹{:,.2f}".format(df["Total_Sales"].max()))
print("Highest Profit   : ₹{:,.2f}".format(df["Profit"].max()))
print("Maximum Quantity :", df["Quantity"].max())

# --------------------------------------------------
# Minimum Values
# --------------------------------------------------

print("\n========== MINIMUM VALUES ==========")

print("Lowest Sale      : ₹{:,.2f}".format(df["Total_Sales"].min()))
print("Lowest Profit    : ₹{:,.2f}".format(df["Profit"].min()))
print("Minimum Quantity :", df["Quantity"].min())

# --------------------------------------------------
# Count Values
# --------------------------------------------------

print("\n========== COUNT ==========")

print("Total Orders :", df["Order_ID"].count())
print("Unique Customers :", df["Customer_Name"].nunique())
print("Unique Cities :", df["City"].nunique())
print("Unique Categories :", df["Category"].nunique())

# --------------------------------------------------
# Category-wise Sales
# --------------------------------------------------

print("\n========== CATEGORY-WISE SALES ==========")

print(df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False))

# --------------------------------------------------
# Region-wise Sales
# --------------------------------------------------

print("\n========== REGION-WISE SALES ==========")

print(df.groupby("Region")["Total_Sales"].sum().sort_values(ascending=False))

# --------------------------------------------------
# Payment Method Count
# --------------------------------------------------

print("\n========== PAYMENT METHODS ==========")

print(df["Payment_Method"].value_counts())

# --------------------------------------------------
# Top 10 Highest Sales
# --------------------------------------------------

print("\n========== TOP 10 SALES ==========")

print(
    df.nlargest(
        10,
        "Total_Sales"
    )[
        [
            "Order_ID",
            "Customer_Name",
            "Category",
            "Product",
            "Total_Sales",
            "Profit"
        ]
    ]
)

print("\nData Analysis Completed Successfully.")