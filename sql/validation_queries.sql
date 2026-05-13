-- This file creates checks for the raw and cleaned data

-- Total raw referral records
SELECT COUNT(*) AS total_raw_records
FROM raw_referrals;

-- Look for duplicates of referral IDs before cleaning
SELECT referral_id, COUNT(*) AS duplicate_count
FROM raw_referrals
WHERE referral_id IS NOT NULL
  AND referral_id != ''
GROUP BY referral_id
HAVING COUNT(*) > 1;

-- Total missing patient IDs before cleaning
SELECT COUNT(*) AS missing_patient_ids
FROM raw_referrals
WHERE patient_id IS NULL
   OR patient_id = '';

-- Check referral priority values before cleaning.
SELECT referral_priority, COUNT(*) AS total
FROM raw_referrals
GROUP BY referral_priority;

-- Referral status values before cleaning.
SELECT referral_status, COUNT(*) AS total
FROM raw_referrals
GROUP BY referral_status;

-- Count all cleaned referral records.
SELECT COUNT(*) AS total_cleaned_records
FROM cleaned_referrals;

-- Check duplicate referral IDs after cleaning.
SELECT referral_id, COUNT(*) AS duplicate_count
FROM cleaned_referrals
GROUP BY referral_id
HAVING COUNT(*) > 1;

--Check missing critical fields after cleaning.
SELECT COUNT(*) AS missing_critical_records
FROM cleaned_referrals
WHERE referral_id IS NULL OR referral_id = ''
   OR patient_id IS NULL OR patient_id = ''
   OR date_of_birth IS NULL OR date_of_birth = ''
   OR hse_area IS NULL OR hse_area = ''
   OR hospital IS NULL OR hospital = ''
   OR department IS NULL OR department = ''
   OR referral_date IS NULL OR referral_date = '';

-- Cleaned referral priority values.
SELECT referral_priority, COUNT(*) AS total
FROM cleaned_referrals
GROUP BY referral_priority;

-- Check final migration status.
SELECT migration_status, COUNT(*) AS total
FROM cleaned_referrals
GROUP BY migration_status;