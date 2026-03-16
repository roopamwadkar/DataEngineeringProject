import logging

logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logging.info("ETL Started")


import pandas as pd
from sqlalchemy import create_engine

# EXTRACT
df = pd.read_csv("data/sales.csv")

print("Columns:")
print(df.columns)

print("\nOriginal Data:")
print(df.head())

# TRANSFORM
df.drop_duplicates(inplace=True)
df.fillna(0, inplace=True)

# Feature Engineering
df["calculated_revenue"] = df["Units Sold"] * df["Unit Price"]

print("\nTransformed Data:")
print(df.head())
assert df["Units Sold"].isnull().sum() == 0
assert df["Unit Price"].isnull().sum() == 0


# LOAD
engine = create_engine("mysql+pymysql://root:root@localhost/salesdb")

df.to_sql("sales", engine, if_exists="append", index=False)

print("\n Data successfully loaded into MySQL!")

logging.info("ETL Finished Successfully")

