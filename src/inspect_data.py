
import pandas as pd

# Load the Supply Chain dataset
file_path = "data/manufacture cleaned set.csv"

df = pd.read_csv(file_path)

# Display basic dataset information
print("Dataset loaded successfully!")

print("\nFirst 5 records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())
print("\nDataset Information:")
print(df.info())

print("\nBasic Statistics:")
print(df.describe())

print("\nProduct Categories:")
print(df["product_category"].value_counts())

print("\nSupplier Ratings:")
print(df["supplier_rating"].describe())