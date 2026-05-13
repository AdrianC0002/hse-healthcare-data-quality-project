#This loads the raw csv file into a SQLite database, which is a simple local database.

from pathlib import Path
import sqlite3
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "data" / "raw_hse_referrals.csv"

DB_PATH = PROJECT_ROOT / "hse_referrals.db"

#Reads the csv file using pandas.
df = pd.read_csv(DATA_PATH, dtype=str)

# Connect to the SQLite database, and if it does not exist then python will create it.
with sqlite3.connect(DB_PATH) as conn:
    # Saves the raw data into a SQL table called raw_referrals.
    df.to_sql("raw_referrals", conn, if_exists="replace", index=False)

    # Check how many records were loaded.
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM raw_referrals")
    total_records = cursor.fetchone()[0]

print(f"Loaded raw referral data into SQLite database: {DB_PATH}")
print(f"Records in raw_referrals table: {total_records}")