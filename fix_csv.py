import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_superstore.csv",
    encoding="utf-8",
    quotechar='"'
)

df.to_csv(
    "data/processed/superstore_fixed.csv",
    index=False,
    encoding="utf-8",
    quoting=1
)

print("Rows:", len(df))
print(df.head())

import pandas as pd

df = pd.read_csv("data/processed/superstore_fixed.csv")

print("Total rows:", len(df))
print("Duplicate Row IDs:", df["Row ID"].duplicated().sum())
print("Missing Row IDs:", df["Row ID"].isna().sum())
print("Sales data type:", df["Sales"].dtype)
print(df[df["Row ID"] == 33])

import pandas as pd

df = pd.read_csv("data/processed/superstore_fixed.csv")

print("Columns:")
print(df.columns.tolist())

print("\nMissing record 33:")
print(df[df["Row ID"] == 33].to_string(index=False))