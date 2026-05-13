import pandas as pd
import streamlit as st

st.title("Synthetic HSE-Style Referral Data Dashboard")

raw_df = pd.read_csv("data/raw_hse_referrals.csv")
cleaned_df = pd.read_csv("data/cleaned_hse_referrals.csv")

st.header("Record Counts")

st.metric("Raw Records", len(raw_df))
st.metric("Cleaned Records", len(cleaned_df))
st.metric("Records Removed", len(raw_df) - len(cleaned_df))

st.header("Referral Priority Breakdown")
priority_counts = cleaned_df["referral_priority"].value_counts()
st.bar_chart(priority_counts)

st.header("Referral Status Breakdown")
status_counts = cleaned_df["referral_status"].value_counts()
st.bar_chart(status_counts)

st.header("Referrals by Hospital")
hospital_counts = cleaned_df["hospital"].value_counts()
st.bar_chart(hospital_counts)

st.header("Cleaned Data Preview")
st.dataframe(cleaned_df.head(20))