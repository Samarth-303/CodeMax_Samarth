import pandas as pd

# Load the CSV dataset
df = pd.read_csv("students.csv")

print("===== Dataset Loaded Successfully =====\n")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Display last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# Display column names
print("\nColumn Names:")
print(df.columns)

# Dataset information
print("\nDataset Information:")
print(df.info())

# Dataset shape
print("\nRows and Columns:")
print(df.shape)

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Data types
print("\nData Types:")
print(df.dtypes)