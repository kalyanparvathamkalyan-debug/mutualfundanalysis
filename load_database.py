import sqlite3
import pandas as pd
import os

print("Loading data into SQLite database...")

# creating folders
os.makedirs('data/db', exist_ok=True)

# Direct sqlite3 connection
db_path = 'data/db/bluestock_mf.db'

def load_csv_to_sqlite(csv_path, table_name, db_path):
    try:
        df = pd.read_csv(csv_path)
        conn = sqlite3.connect(db_path)
        df.to_sql(table_name, conn,
                if_exists='replace',
                index=False)
        count = conn.execute(
            f'SELECT COUNT(*) FROM {table_name}'
        ).fetchone()[0]
        conn.close()
        print(f"{table_name}: {count} rows loaded!")
    except Exception as e:
        print(f"{table_name} ERROR: {e}")

# Load all tables
load_csv_to_sqlite(
    'data/processed/clean_fund_master.csv',
    'dim_fund', db_path
)
load_csv_to_sqlite(
    'data/processed/clean_nav.csv',
    'fact_nav', db_path
)
load_csv_to_sqlite(
    'data/processed/clean_transactions.csv',
    'fact_transactions', db_path
)
load_csv_to_sqlite(
    'data/processed/clean_performance.csv',
    'fact_performance', db_path
)
load_csv_to_sqlite(
    'data/processed/clean_aum_by_fund_house.csv',
    'fact_aum', db_path
)

# Verify all tables
print("\n--- Verification ---")
conn = sqlite3.connect(db_path)
tables = ['dim_fund', 'fact_nav',
          'fact_transactions',
          'fact_performance', 'fact_aum']
for table in tables:
    cursor = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
    )
    print(cursor.fetchall())
    count = conn.execute(
        f'SELECT COUNT(*) FROM {table}'
    ).fetchone()[0]
    print(f"{table}:{count} rows")
conn.close()
print("\nDatabase ready")