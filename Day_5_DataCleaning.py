import pandas as pd

# Load Dataset
df = pd.read_csv("employee_data.csv")

print("========== Original Dataset ==========\n")
print(df)

# -----------------------------------
# Missing Values
# -----------------------------------

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing Age with median
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Salary with mean
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# -----------------------------------
# Remove Duplicates
# -----------------------------------

df = df.drop_duplicates()

# -----------------------------------
# Correct Data Types
# -----------------------------------

df["Age"] = df["Age"].astype(int)
df["Salary"] = df["Salary"].astype(int)

# -----------------------------------
# Final Clean Dataset
# -----------------------------------

print("\n========== Clean Dataset ==========\n")
print(df)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())