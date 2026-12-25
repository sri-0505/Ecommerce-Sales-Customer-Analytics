import pandas as pd

df = pd.read_csv("data/mysql_ready.csv")

missing_ids = [
    33, 77, 106, 199, 256, 275, 278, 300, 340, 344
]

print(df[df["Row_ID"].isin(missing_ids)].to_string(index=False))