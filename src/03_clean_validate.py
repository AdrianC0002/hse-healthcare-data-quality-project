from pathlib import Path
import sqlite3
import pandas as pd
from cleaning_utils import parse_date, clean_text

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
REPORTS_DIR = PROJECT_ROOT / "reports"

DB_PATH = PROJECT_ROOT / "hse_referrals.db"

RAW_PATH = DATA_DIR / "raw_hse_referrals.csv"
CLEANED_PATH = DATA_DIR / "cleaned_hse_referrals.csv"
REPORT_PATH = REPORTS_DIR / "data_quality_report.txt"

REPORTS_DIR.mkdir(exist_ok=True)

# Load the raw dataset.
df_raw = pd.read_csv(RAW_PATH, dtype=str)

original_record_count = len(df_raw)

# These are checks before cleaning occurs.
duplicate_rows_before = df_raw.duplicated().sum()
duplicate_referral_ids_before = df_raw.duplicated(subset=["referral_id"]).sum()
missing_referral_ids_before = (df_raw["referral_id"].fillna("").str.strip() == "").sum()
missing_patient_ids_before = (df_raw["patient_id"].fillna("").str.strip() == "").sum()

df = df_raw.copy()

# Replace empty strings with missing values.
df = df.replace(r"^\s*$", pd.NA, regex=True)

# These are the text columns that will be cleaned.
text_columns = [
    "referral_id",
    "patient_id",
    "first_name",
    "last_name",
    "gender",
    "hse_area",
    "hospital",
    "department",
    "referral_priority",
    "referral_status",
    "consultant_code",
    "email",
    "phone"
]

# Clean spaces from each text column.
for col in text_columns:
    df[col] = clean_text(df[col])

# Standardise first names and last names. So an example may be JAMIE, becomes Jamie.
df["first_name"] = df["first_name"].str.title()
df["last_name"] = df["last_name"].str.title()

# Standardise email addresses to lowercase.
df["email"] = df["email"].str.lower()

# Standardise gender values.
gender_map = {
    "m": "Male",
    "male": "Male",
    "f": "Female",
    "female": "Female",
    "u": "Unknown",
    "unknown": "Unknown"
}

# Convert gender to lowercase, map it, and if it cannot be mapped, then use unknown.
df["gender"] = df["gender"].str.lower().map(gender_map).fillna("Unknown")

# Standardise HSE area names.
hse_area_map = {
    "hse dublin and midlands": "HSE Dublin and Midlands",
    "dublin midlands": "HSE Dublin and Midlands",
    "dublin & midlands": "HSE Dublin and Midlands",
    "hse dublin and north east": "HSE Dublin and North East",
    "dublin north east": "HSE Dublin and North East",
    "hse south west": "HSE South West",
    "south west": "HSE South West"
}

# Convert to lowercase and map to clean HSE area names.
df["hse_area"] = df["hse_area"].str.lower().map(hse_area_map)

# Standardise hospital names.
hospital_map = {
    "tallaght university hospital": "Tallaght University Hospital",
    "tuh": "Tallaght University Hospital",
    "st james hospital": "St James's Hospital",
    "st james's hospital": "St James's Hospital",
    "st james": "St James's Hospital",
    "beaumont hospital": "Beaumont Hospital",
    "beaumont": "Beaumont Hospital",
    "mater hospital": "Mater Misericordiae University Hospital",
    "mater misericordiae university hospital": "Mater Misericordiae University Hospital"
}

# Convert to lowercase and map to clean hospital names.
df["hospital"] = df["hospital"].str.lower().map(hospital_map)

# Standardise department names.
department_map = {
    "cardiology": "Cardiology",
    "cardio": "Cardiology",
    "dermatology": "Dermatology",
    "orthopaedics": "Orthopaedics",
    "orthopedics": "Orthopaedics",
    "ortho": "Orthopaedics",
    "neurology": "Neurology"
}

# Convert to lowercase and map to clean department names.
df["department"] = df["department"].str.lower().map(department_map)

# Standardise referral priorities.
priority_map = {
    "routine": "Routine",
    "urgent": "Urgent",
    "asap": "Urgent",
    "high": "Urgent",
    "emergency": "Emergency"
}

# Convert to lowercase, map values, and use Unknown if missing.
df["referral_priority"] = df["referral_priority"].str.lower().map(priority_map).fillna("Unknown")

# Standardise referral statuses.
status_map = {
    "waiting": "Waiting",
    "scheduled": "Scheduled",
    "completed": "Completed",
    "done": "Completed",
    "cancelled": "Cancelled"
}

# Convert to lowercase, map values, and then if missing, use unknown
df["referral_status"] = df["referral_status"].str.lower().map(status_map).fillna("Unknown")

# Convert date columns into a consistent date format.
for col in ["date_of_birth", "referral_date", "appointment_date"]:
    df[col] = df[col].apply(parse_date)

# Count invalid dates after parsing.
invalid_dob_after_parsing = df["date_of_birth"].isna().sum()
invalid_referral_date_after_parsing = df["referral_date"].isna().sum()

# Remove exact duplicate rows.
df = df.drop_duplicates()

# Remove duplicate referral IDs.
df = df.drop_duplicates(subset=["referral_id"], keep="first")

# These fields must be missing, as they are crucial for migration.
critical_fields = [
    "referral_id",
    "patient_id",
    "first_name",
    "last_name",
    "date_of_birth",
    "hse_area",
    "hospital",
    "department",
    "referral_date"
]

# Count records before removing missing critical fields.
before_critical_filter = len(df)

# Remove records with missing critical fields.
df = df.dropna(subset=critical_fields)

# Count how many records were removed.
records_removed_missing_critical = before_critical_filter - len(df)

# Create age from date of birth.
today = pd.Timestamp.today().normalize()
df["age"] = ((today - df["date_of_birth"]).dt.days // 365).astype("Int64")

# Remove the unrealistic ages, I used ages from 0-120 years old.
before_age_filter = len(df)
df = df[(df["age"] >= 0) & (df["age"] <= 120)]
records_removed_invalid_age = before_age_filter - len(df)

# Count appointment dates that happen before referral dates.
appointments_before_referral = (
    df["appointment_date"].notna()
    & (df["appointment_date"] < df["referral_date"])
).sum()

# If appointment date is before referral date, mark the appointment date as missing.
df.loc[df["appointment_date"] < df["referral_date"], "appointment_date"] = pd.NaT

# Create a new column showing the number of days from referral to appointment.
df["days_to_appointment"] = (df["appointment_date"] - df["referral_date"]).dt.days.astype("Int64")

df["email"] = df["email"].fillna("Not Provided")
df["phone"] = df["phone"].fillna("Not Provided")
df["consultant_code"] = df["consultant_code"].fillna("Not Assigned")

# This shows that the cleaned record is ready for migration.
df["migration_status"] = "Ready"


target_columns = [
    "referral_id",
    "patient_id",
    "first_name",
    "last_name",
    "date_of_birth",
    "age",
    "gender",
    "hse_area",
    "hospital",
    "department",
    "referral_date",
    "appointment_date",
    "days_to_appointment",
    "referral_priority",
    "referral_status",
    "consultant_code",
    "email",
    "phone",
    "migration_status"
]

# This is the final cleaned dataset.
df_cleaned = df[target_columns].copy()

# Convert dates into YYYY-MM-DD format.
for col in ["date_of_birth", "referral_date", "appointment_date"]:
    df_cleaned[col] = df_cleaned[col].dt.strftime("%Y-%m-%d")

# Save the cleaned dataset as a CSV file.
df_cleaned.to_csv(CLEANED_PATH, index=False)

# Load the cleaned dataset into SQLite.
with sqlite3.connect(DB_PATH) as conn:
    df_cleaned.to_sql("cleaned_referrals", conn, if_exists="replace", index=False)

# Final checks after cleaning.
final_record_count = len(df_cleaned)
duplicate_referral_ids_after = df_cleaned.duplicated(subset=["referral_id"]).sum()

# Count missing critical values after cleaning.
missing_critical_after = df_cleaned[
    [
        "referral_id",
        "patient_id",
        "date_of_birth",
        "hse_area",
        "hospital",
        "department",
        "referral_date"
    ]
].isna().sum().sum()

# Create a simple text report.
report = f"""
Synthetic HSE-Style Healthcare Data Quality Report

Project purpose:
The purpose of this project is to simulate a healthcare data quality and migration preparation workflow, using synthetic HSE-style outpatient refrral data.
This data is not real world information.

Original raw record count: {original_record_count}
Final cleaned record count: {final_record_count}
Total records removed: {original_record_count - final_record_count}

Issues found before cleaning:
- Fully duplicated rows: {duplicate_rows_before}
- Duplicate referral IDs: {duplicate_referral_ids_before}
- Missing referral IDs: {missing_referral_ids_before}
- Missing patient IDs: {missing_patient_ids_before}
- Invalid or missing dates of birth after parsing: {invalid_dob_after_parsing}
- Invalid or missing referral dates after parsing: {invalid_referral_date_after_parsing}
- Appointment dates before referral dates: {appointments_before_referral}

Cleaning and preprocessing actions completed:
- Removed fully duplicated rows
- Removed duplicate referral IDs
- Removed records missing critical migration fields
- Standardised names, email addresses, gender values, HSE areas, hospital names, departments, referral priorities, and referral statuses
- Converted mixed date formats into a consistent format
- Created age and days_to_appointment fields
- Marked appointment dates before referral dates as missing
- Filled non-critical missing values for email, phone, and consultant code
- Added a migration_status field
- Exported a cleaned migration-ready dataset

Records removed during key cleaning stages:
- Missing critical fields removed: {records_removed_missing_critical}
- Invalid age records removed: {records_removed_invalid_age}

Validation after cleaning:
- Duplicate referral IDs remaining: {duplicate_referral_ids_after}
- Missing critical values remaining: {missing_critical_after}

Final output files:
- data/raw_hse_referrals.csv
- data/cleaned_hse_referrals.csv
- hse_referrals.db
- reports/data_quality_report.txt
"""

# Save the report as a text file.
REPORT_PATH.write_text(report.strip(), encoding="utf-8")

# Print success messages.
print(f"Cleaned dataset saved to: {CLEANED_PATH}")
print(f"Data quality report saved to: {REPORT_PATH}")
print(f"Final cleaned records: {final_record_count}")