import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# EXTRACT STEP
# -----------------------------

# Read customer CSV file
customers_df = pd.read_csv("customer_details.csv")
print(customers_df.columns)

# Read basket CSV file
basket_df = pd.read_csv("basket_details.csv")


# -----------------------------
# TRANSFORM STEP
# -----------------------------

# Remove duplicate rows
customers_df = customers_df.drop_duplicates()
basket_df = basket_df.drop_duplicates()

# Fill null values with 0
customers_df = customers_df.fillna(0)
basket_df = basket_df.fillna(0)

# Convert datatypes
customers_df["customer_id"] = customers_df["customer_id"].astype(int)
customers_df["customer_age"] = customers_df["customer_age"].astype(int)
customers_df["sex"] = customers_df["sex"].astype("string")

basket_df["customer_id"] = basket_df["customer_id"].astype(int)
basket_df["basket_count"] = basket_df["basket_count"].astype(int)

# Join both datasets using customer_id
final_df = pd.merge(
    customers_df,
    basket_df,
    on="customer_id",
    how="inner"
)


# -----------------------------
# LOAD STEP
# -----------------------------

# PostgreSQL connection
# from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://postgres:Plohith%4045@localhost:5432/etl_project_db"
)

# Load final dataframe into PostgreSQL
final_df.to_sql(
    "customer_basket_data",   # Table name in PostgreSQL
    engine,
    if_exists="replace",      # Replace table if already exists
    index=False               # Do not add extra index column
)

# Success message
print("ETL Pipeline Completed Successfully 🚀")