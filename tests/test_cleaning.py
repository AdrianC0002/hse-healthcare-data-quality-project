import pandas as pd
from src.cleaning_utils import parse_date


def test_parse_valid_date():
    result = parse_date("2024-01-15")
    assert result == pd.Timestamp("2024-01-15")


def test_parse_invalid_date():
    result = parse_date("31/02/1990")
    assert pd.isna(result)