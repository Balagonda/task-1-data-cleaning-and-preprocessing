import pandas as pd

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

# Display First 5 Rows
print("FIRST 5 ROWS")
print(df.head())

# Dataset Information
print("\nDATASET INFO")
print(df.info())

# Check Missing Values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Remove Duplicate Rows
df = df.drop_duplicates()

print("\nDUPLICATES REMOVED")

# Clean Column Names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nCLEAN COLUMN NAMES")
print(df.columns)

# Fill Missing Values for Text Columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna("unknown")

# Fill Missing Values for Numeric Columns
for col in df.select_dtypes(include=["int64", "float64"]).columns:
    df[col] = df[col].fillna(df[col].median())

print("\nMISSING VALUES HANDLED")

# Standardize Text Data
for col in df.select_dtypes(include="object").columns:
    df[col] = (
        df[col]
        .astype(str)
        .str.strip()
        .str.lower()
    )

print("\nTEXT STANDARDIZED")

# Convert Date Column
if "date_added" in df.columns:
    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

print("\nDATE FORMAT FIXED")

# Check Data Types
print("\nDATA TYPES")
print(df.dtypes)

# Final Dataset Preview
print("\nFINAL DATA")
print(df.head())

# Dataset Shape
print("\nFINAL SHAPE")
print(df.shape)

# Save Cleaned Dataset
df.to_csv("cleaned_netflix_titles.csv", index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY")