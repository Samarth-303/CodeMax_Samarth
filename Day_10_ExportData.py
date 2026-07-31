import pandas as pd

# --------------------------------------
# Load Dataset
# --------------------------------------

df = pd.read_csv("retail_sales_dataset.csv")

print("Original Dataset Shape:", df.shape)

# --------------------------------------
# Data Cleaning
# --------------------------------------

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing Payment Method
df["Payment_Method"] = df["Payment_Method"].fillna("Unknown")

# Fill missing Profit values with median
df["Profit"] = df["Profit"].fillna(df["Profit"].median())

# Convert Order Date to datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# --------------------------------------
# Save Cleaned Dataset
# --------------------------------------

output_file = "cleaned_retail_sales_dataset.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print(f"\nDataset exported successfully as '{output_file}'")