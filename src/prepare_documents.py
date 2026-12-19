
import pandas as pd
import os
import json

DATA_PATH = "data/manufacture cleaned set.csv"

if not os.path.exists(DATA_PATH):
    print("Dataset not found!")
    exit()

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Total records:", len(df))

# Identify low-stock products
low_stock = df[
    df["current_stock"] <= df["reorder_level"]
].copy()

low_stock["inventory_status"] = "LOW STOCK"

# Select 1000 normal-stock products
normal_stock = df[
    df["current_stock"] > df["reorder_level"]
].head(1000).copy()

normal_stock["inventory_status"] = "NORMAL STOCK"

# Combine records
selected_data = pd.concat(
    [low_stock, normal_stock]
)

# Role-specific document fields
role_columns = {

    "admin": list(df.columns),

    "management": list(df.columns),

    "supply_chain_manager": list(df.columns),

    "inventory_manager": [
        "product_id",
        "product_category",
        "brand",
        "current_stock",
        "reorder_level",
        "safety_stock",
        "inventory_turnover",
        "inventory_status",
        "warehouse_id",
        "warehouse_location"
    ],

    "procurement_manager": [
        "product_id",
        "product_category",
        "supplier_id",
        "supplier_rating",
        "lead_time_days"
    ],

    "supplier_manager": [
        "product_id",
        "supplier_id",
        "supplier_rating",
        "lead_time_days"
    ]
}

os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/role_documents.jsonl"

total_documents = 0

with open(output_path, "w", encoding="utf-8") as file:

    for index, row in selected_data.iterrows():

        for role, columns in role_columns.items():

            available_columns = [
                col for col in columns
                if col in selected_data.columns
            ]

            content = "\n".join(
                f"{column}: {row[column]}"
                for column in available_columns
            )

            document = {
                "id": int(index),
                "role": role,
                "content": content
            }

            file.write(
                json.dumps(document, ensure_ascii=False) + "\n"
            )

            total_documents += 1

print("\nRole-Based Documents prepared successfully!")

print("Low-stock records:", len(low_stock))
print("Normal-stock records:", len(normal_stock))
print("Total role-based documents:", total_documents)

print("Saved at:", output_path)
