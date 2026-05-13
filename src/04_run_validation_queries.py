# This script runs SQL validation queries.
# It prints checks before and after cleaning.
# This helps show that SQL was used to check data quality.

from pathlib import Path
import sqlite3
import pandas as pd

# Find the main project folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Set the database path.
DB_PATH = PROJECT_ROOT / "hse_referrals.db"

# A dictionary of all SQL queries.

queries = {
    "Total raw referral records": """
        SELECT COUNT(*) AS total_raw_records
        FROM raw_referrals;
    """,

    "Duplicate referral IDs before cleaning": """
        SELECT referral_id, COUNT(*) AS duplicate_count
        FROM raw_referrals
        WHERE referral_id IS NOT NULL
          AND referral_id != ''
        GROUP BY referral_id
        HAVING COUNT(*) > 1;
    """,

    "Missing patient IDs before cleaning": """
        SELECT COUNT(*) AS missing_patient_ids
        FROM raw_referrals
        WHERE patient_id IS NULL
           OR patient_id = '';
    """,

    "Referral priority values before cleaning": """
        SELECT referral_priority, COUNT(*) AS total
        FROM raw_referrals
        GROUP BY referral_priority;
    """,

    "Referral status values before cleaning": """
        SELECT referral_status, COUNT(*) AS total
        FROM raw_referrals
        GROUP BY referral_status;
    """,

    "Total cleaned referral records": """
        SELECT COUNT(*) AS total_cleaned_records
        FROM cleaned_referrals;
    """,

    "Duplicate referral IDs after cleaning": """
        SELECT referral_id, COUNT(*) AS duplicate_count
        FROM cleaned_referrals
        GROUP BY referral_id
        HAVING COUNT(*) > 1;
    """,

    "Missing critical fields after cleaning": """
        SELECT COUNT(*) AS missing_critical_records
        FROM cleaned_referrals
        WHERE referral_id IS NULL OR referral_id = ''
           OR patient_id IS NULL OR patient_id = ''
           OR date_of_birth IS NULL OR date_of_birth = ''
           OR hse_area IS NULL OR hse_area = ''
           OR hospital IS NULL OR hospital = ''
           OR department IS NULL OR department = ''
           OR referral_date IS NULL OR referral_date = '';
    """,

    "Cleaned priority distribution": """
        SELECT referral_priority, COUNT(*) AS total
        FROM cleaned_referrals
        GROUP BY referral_priority;
    """,

    "Migration status count": """
        SELECT migration_status, COUNT(*) AS total
        FROM cleaned_referrals
        GROUP BY migration_status;
    """
}

# Connect to the SQLite database.
with sqlite3.connect(DB_PATH) as conn:
    # Run each query and print the result.
    for title, query in queries.items():
        print("\n" + "=" * 60)
        print(title)
        print("=" * 60)

        # Run the SQL query and store the result in a pandas DataFrame.
        result = pd.read_sql_query(query, conn)

        # Print the result.
        print(result)