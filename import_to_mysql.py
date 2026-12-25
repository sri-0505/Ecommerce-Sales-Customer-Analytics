import pandas as pd
import mysql.connector

# Read CSV
df = pd.read_csv("data/mysql_ready.csv")

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="YOUR_PASSWORD",
    database="ecommerce_analytics"
)

cursor = conn.cursor()

# Clear only the new test table
cursor.execute("TRUNCATE TABLE superstore_final")

# Prepare insert query
columns = ", ".join(df.columns)
placeholders = ", ".join(["%s"] * len(df.columns))

query = f"INSERT INTO superstore_final ({columns}) VALUES ({placeholders})"

# Convert NaN values to None
data = [
    tuple(None if pd.isna(value) else value for value in row)
    for row in df.itertuples(index=False, name=None)
]

# Insert in batches
cursor.executemany(query, data)
conn.commit()

print("Records inserted:", cursor.rowcount)

cursor.close()
conn.close()