# Synthetic HSE-Style Healthcare Data Quality Project

## Project Overview

This project simulates a healthcare data quality and migration preparation workflow using synthetic HSE-style outpatient referral data.

In this project, the aim is to use Python, pandas, SQL and SQLite to show that it can be used to inspect, clean, validate, and prepare healthcare-related data for migration into a cleaner database structure.

This project is inspired by healthcare IT and administrative data environments, but it does not use any real HSE data, real patient information, or internal healthcare system data. All records are fully synthetic.

## Why This Project Was Created

I created this project to develop practical data skills in a healthcare-style conext.

It focuses on:

- data cleaning
- data validation
- SQL querying
- Python scripting
- ETL
- migration preparation
- data quality reporting
- unit testing
- dashboard creation


These skills are important in healthcare data and digital transformation roles because inaccurate or incomplete data can affect reporting, operations, and patient record quality.

## Tools Used

- Python
- pandas
- SQLite
- SQL
- pytest
- Streamlit
- VS Code
- GitHub

## Project Structure

```text
hse-healthcare-data-quality-project/
│
├── data/
│   ├── raw_hse_referrals.csv
│   └── cleaned_hse_referrals.csv
│
├── sql/
│   └── validation_queries.sql
│
├── src/
│   ├── 01_generate_synthetic_hse_data.py
│   ├── 02_load_to_database.py
│   ├── 03_clean_validate.py
│   ├── 04_run_validation_queries.py
│   └── cleaning_utils.py
│
├── tests/
│   └── test_cleaning.py
│
├── reports/
│   └── data_quality_report.txt
│
├── dashboard.py
├── README.md
├── requirements.txt
├── .gitignore
└── hse_referrals.db
```

## Dataset

The dataset is a synthetic outpatient referral dataset. It contains fake healthcare-style referral records.

The dataset includes fields such as:

- referral ID
- patient ID
- first name
- last name
- date of birth
- gender
- HSE area
- hospital
- department
- referral date
- appointment date
- referral priority
- referral status
- consultant code
- email
- phone number

In the raw dataset I created intentional data quality issues, including:

- duplicate referral records
- duplicate referral IDs
- missing patient IDs
- inconsistent gender values
- inconsistent hospital names
- inconsistent department names
- invalid dates
- appointment dates before referral dates
- missing contact details
- inconsistent referral priorities and statuses

## ETL Process

### Extract

Synthetic referral data was generated using Python and saved as a CSV file called `raw_hse_referrals.csv`.

### Transform

The data was cleaned and transformed using Python and pandas.

This included:

- removing duplicate records
- removing duplicate referral IDs
- handling missing critical fields
- standardising gender values
- standardising HSE area names
- standardising hospital names
- standardising department names
- standardising referral priorities
- standardising referral statuses
- converting date fields into a consistent format
- creating age from date of birth
- creating days to appointment
- marking invalid appointment dates as missing

### Load

The raw and cleaned datasets were loaded into a SQLite database.

The raw table is called:

```text
raw_referrals
```

The cleaned table is called:

```text
cleaned_referrals
```

## Data Cleaning and Preprocessing
I cleaned the dataset to prepare it for migration.

Critical fields such as referral ID, patient ID, date of birth, hospital, department, HSE area, and referral date were required because they are important for identifying and processing referral records.

Non-critical fields such as email, phone number, and consultant code were filled with default values where missing.

## SQL Validation Checks

SQL was used to validate the data before and after cleaning.

Examples of checks included:

```sql
SELECT referral_id, COUNT(*) AS duplicate_count
FROM raw_referrals
WHERE referral_id IS NOT NULL
  AND referral_id != ''
GROUP BY referral_id
HAVING COUNT(*) > 1;
```

```sql
SELECT COUNT(*) AS missing_critical_records
FROM cleaned_referrals
WHERE referral_id IS NULL OR referral_id = ''
   OR patient_id IS NULL OR patient_id = ''
   OR date_of_birth IS NULL OR date_of_birth = ''
   OR hse_area IS NULL OR hse_area = ''
   OR hospital IS NULL OR hospital = ''
   OR department IS NULL OR department = ''
   OR referral_date IS NULL OR referral_date = '';
```
## Unit Testing

I created tests to ensure the functions work correctly.

The tests focus on reusable cleaning functions, such as:

- checking that valid dates are converted correctly
- checking that invalid dates are handled as missing values
- checking that text values can be cleaned consistently

Command to test: python -m pytest

## Streamlit Dashboard

A dashboard was created to display a visual representation of the cleaned data.

The dashboard includes:

- raw record count
- cleaned record count
- records removed during cleaning
- referral priority breakdown
- referral status breakdown
- referrals by hospital
- preview of the cleaned dataset

The dashboard can be run locally using: streamlit run dashboard.py

The Streamlit dashboard for this project has been deployed online.

[View Live Dashboard](https://hse-healthcare-data-quality-project-drdxidmxntmbs6goxu7x55.streamlit.app/)
## Project Outputs

The project produces:

- raw_hse_referrals.csv
- cleaned_hse_referrals.csv
- hse_referrals.db
- validation_queries.sql
- data_quality_report.txt
- dashboard.py
- test_cleaning.py
- Deployed Streamlit dashboard: [View here](https://hse-healthcare-data-quality-project-drdxidmxntmbs6goxu7x55.streamlit.app/)
## What I Learned

What I learned from this project is that Python and SQL can work/be used together in a workflow, and in this case it was in a healthcare-style workflow.

I learned how to:

- generate synthetic healthcare-style data
- identify common data quality issues
- clean and standardise messy data
- use SQL to validate raw and cleaned data
- prepare data for migration
- create a data quality report
- write basic unit tests using pytest
- create a simple dashboard using Streamlit

## Future Improvements

Future improvements could include:

- adding more unit tests
- adding logging
- improving the dashboard design