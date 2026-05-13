# This script creates fake HSE-style referral data, also it does not include real HSE data.


from pathlib import Path
import random
from datetime import datetime, timedelta
import pandas as pd

# This makes sure that the data is the same every time the script is run.
random.seed(42)



PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

first_names = [
    "john", "sarah", "michael", "emma", "david", "laura",
    "adam", "aoife", "sean", "niamh", "paul", "rachel"
]


last_names = [
    "murphy", "kelly", "byrne", "walsh", "ryan", "obrien",
    "doyle", "mccarthy", "gallagher", "nolan", "keane", "dunne"
]

genders = ["M", "Male", "male", "F", "Female", "female", "U", "Unknown", ""]

hse_areas = [
    "HSE Dublin and Midlands", "dublin midlands", "Dublin & Midlands",
    "HSE Dublin and North East", "dublin north east",
    "HSE South West", "south west", ""
]

hospitals = [
    "Tallaght University Hospital", "tallaght university hospital", "TUH",
    "St James Hospital", "St James's Hospital", "st james",
    "Beaumont Hospital", "beaumont",
    "Mater Hospital", "Mater Misericordiae University Hospital",
    "Unknown Clinic", ""
]

departments = [
    "Cardiology", "cardiology", "CARDIO",
    "Dermatology", "dermatology",
    "Orthopaedics", "Orthopedics", "ortho",
    "Neurology", "neurology",
    ""
]

priorities = ["Routine", "routine", "Urgent", "urgent", "Emergency", "ASAP", "High", ""]
statuses = ["Waiting", "waiting", "Scheduled", "scheduled", "Completed", "done", "Cancelled", "cancelled", ""]

#This will store all the rows.
rows = []

#This "for" loop creates 350 referral records
for i in range(1, 351):
    # A referral ID.
    referral_id = f"REF{100000 + i}"

    patient_id = f"PAT{200000 + random.randint(1, 280)}"

    #Random first and last name is chosen.
    first_name = random.choice(first_names)
    last_name = random.choice(last_names)

    #This will create spaces and give capital letters to some names, the purpose of this is to create problems that can be fixed while cleaning.
    if i % 11 == 0:
        first_name = "  " + first_name.upper() + "  "

    if i % 13 == 0:
        last_name = "  " + last_name.upper() + "  "

    dob = datetime(random.randint(1940, 2006), random.randint(1, 12), random.randint(1, 28))

    #This will create different date formats for different people.
    if i % 4 == 0:
        date_of_birth = dob.strftime("%d/%m/%Y")
    elif i % 5 == 0:
        date_of_birth = dob.strftime("%Y-%m-%d")
    else:
        date_of_birth = dob.strftime("%m/%d/%Y")

    # This creates a referral date.
    referral_date_dt = datetime(2021, 1, 1) + timedelta(days=random.randint(0, 1200))
    
    #Creates an appointment date after the referral.
    appointment_date_dt = referral_date_dt + timedelta(days=random.randint(0, 180))

    if i % 3 == 0:
        referral_date = referral_date_dt.strftime("%d/%m/%Y")
    else:
        referral_date = referral_date_dt.strftime("%Y-%m-%d")

    if i % 6 == 0:
        appointment_date = appointment_date_dt.strftime("%d/%m/%Y")
    else:
        appointment_date = appointment_date_dt.strftime("%Y-%m-%d")
    
    #Invalid/Missing/Duplicate information
    if i % 37 == 0:
        date_of_birth = "31/02/1990"

    if i % 41 == 0:
        referral_date = "not a date"

    if i % 43 == 0:
        appointment_date = ""

    if i % 55 == 0:
        appointment_date = (referral_date_dt - timedelta(days=10)).strftime("%Y-%m-%d")

    if i % 59 == 0:
        referral_id = f"REF{100000 + i - 1}"

    if i % 61 == 0:
        patient_id = ""

    if i % 67 == 0:
        referral_id = ""

    hospital = random.choice(hospitals)
    department = random.choice(departments)
    hse_area = random.choice(hse_areas)
    priority = random.choice(priorities)
    status = random.choice(statuses)

    consultant_code = f"CON{random.randint(100, 999)}"

    if i % 29 == 0:
        consultant_code = ""

    email = f"{first_name.strip().lower()}.{last_name.strip().lower()}{i}@example.com"

    if i % 31 == 0:
        email = ""

    if i % 73 == 0:
        email = "duplicate.email@example.com"

    phone = f"08{random.randint(10000000, 99999999)}"

    if i % 47 == 0:
        phone = ""

    #This adds the row to the list (rows).
    rows.append({
        "referral_id": referral_id,
        "patient_id": patient_id,
        "first_name": first_name,
        "last_name": last_name,
        "date_of_birth": date_of_birth,
        "gender": random.choice(genders),
        "hse_area": hse_area,
        "hospital": hospital,
        "department": department,
        "referral_date": referral_date,
        "appointment_date": appointment_date,
        "referral_priority": priority,
        "referral_status": status,
        "consultant_code": consultant_code,
        "email": email,
        "phone": phone
    })

df = pd.DataFrame(rows)

df = pd.concat([df, df.sample(12, random_state=42)], ignore_index=True)

#This sets the output file path
output_path = DATA_DIR / "raw_hse_referrals.csv"

#Save the dataset as a csv file
df.to_csv(output_path, index=False)

#Confirmation
print(f"HSE referral dataset created: {output_path}")
print(f"Rows created: {len(df)}")