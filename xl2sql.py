import sqlite3
import pandas as pd

# --- Load SQL dump into SQLite ---
conn = sqlite3.connect("mydata.db")
cursor = conn.cursor()
with open("cleaned_data.sql", "r", encoding="utf-8") as f:
    cursor.executescript(f.read())
conn.commit()

# --- Explore tables ---
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [t[0] for t in cursor.fetchall()]
print("Tables:", tables)

# --- Show schema + 5 rows from first table ---
if tables:
    table = tables[0]
    cursor.execute(f"PRAGMA table_info({table});")
    print(f"\nSchema of {table}:", cursor.fetchall())

    cursor.execute(f"SELECT * FROM {table} LIMIT 5;")
    print(f"\nSample rows from {table}:", cursor.fetchall())

    # --- Query with Pandas ---
    df = pd.read_sql_query(f"SELECT * FROM {table} LIMIT 10;", conn)
    print("\nDataFrame preview:\n", df)
