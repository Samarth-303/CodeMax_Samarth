import pandas as pd

# Load Dataset
df = pd.read_csv("retail_sales_dataset.csv")

print("========== ORIGINAL DATASET ==========\n")
print(df.head())

# ---------------------------------------
# Dataset Information
# ---------------------------------------

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

# ---------------------------------------
# Selecting Columns
# ---------------------------------------

print("\n========== CUSTOMER & SALES DETAILS ==========\n")
print(df[["Customer_Name", "City", "Category", "Total_Sales"]])

# ---------------------------------------
# Filter 1 : Electronics Products
# ---------------------------------------

electronics = df[df["Category"] == "Electronics"]

print("\n========== ELECTRONICS PRODUCTS ==========\n")
print(electronics)

# ---------------------------------------
# Filter 2 : High Sales (> ₹50,000)
# ---------------------------------------

high_sales = df[df["Total_Sales"] > 50000]

print("\n========== SALES GREATER THAN ₹50,000 ==========\n")
print(high_sales)

# ---------------------------------------
# Filter 3 : South Region
# ---------------------------------------

south_region = df[df["Region"] == "South"]

print("\n========== SOUTH REGION ==========\n")
print(south_region)

# ---------------------------------------
# Filter 4 : UPI Payments
# ---------------------------------------

upi = df[df["Payment_Method"] == "UPI"]

print("\n========== UPI PAYMENTS ==========\n")
print(upi)

# ---------------------------------------
# Multiple Conditions
# ---------------------------------------

filtered = df[
    (df["Category"] == "Electronics") &
    (df["Region"] == "South") &
    (df["Total_Sales"] > 50000)
]

print("\n========== SOUTH REGION ELECTRONICS (>₹50,000) ==========\n")
print(filtered)

# ---------------------------------------
# Sorting
# ---------------------------------------

print("\n========== SORT BY TOTAL SALES (Ascending) ==========\n")
print(df.sort_values(by="Total_Sales"))

print("\n========== SORT BY TOTAL SALES (Descending) ==========\n")
print(df.sort_values(by="Total_Sales", ascending=False))

print("\n========== SORT BY PROFIT (Highest First) ==========\n")
print(df.sort_values(by="Profit", ascending=False))

# ---------------------------------------
# Save Filtered Dataset
# ---------------------------------------

filtered.to_csv("filtered_sales_data.csv", index=False)

print("\nFiltered dataset saved successfully as 'filtered_sales_data.csv'")