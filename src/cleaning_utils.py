
from datetime import datetime
import pandas as pd


def parse_date(value):
    """
    Convert different date formats into a proper pandas date.

    If the date is valid, it returns a pandas Timestamp.
    If the date is invalid, it returns NaT.
    NaT means missing date.
    """

    if pd.isna(value):
        return pd.NaT

    value = str(value).strip()

    possible_formats = ["%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"]

    for date_format in possible_formats:
        try:
            return pd.to_datetime(datetime.strptime(value, date_format))
        except ValueError:
            continue

    return pd.NaT


def clean_text(series):
    """
    Remove spaces from the start and end of text values.
    """

    return series.astype("string").str.strip()