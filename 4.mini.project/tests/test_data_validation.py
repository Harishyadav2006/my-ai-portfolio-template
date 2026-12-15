import pandas as pd
import pytest
from src.data_loader import load_stock_csv, DataValidationError

def good_df(n=250):
    dates = pd.bdate_range("2024-01-01", periods=n)
    return pd.DataFrame({"date": dates, "symbol": "ABC", "open": 10., "high": 12., "low": 9., "close": 11., "volume": 1000})

def test_valid_csv_passes():
    assert len(load_stock_csv(good_df())) == 250

def test_empty_csv_fails():
    with pytest.raises(DataValidationError):
        load_stock_csv(pd.DataFrame())

def test_missing_columns_fails():
    with pytest.raises(DataValidationError):
        load_stock_csv(good_df().drop(columns=["volume"]))

def test_invalid_date_fails():
    df = good_df()
    df.loc[0, "date"] = "not-a-date"
    with pytest.raises(DataValidationError):
        load_stock_csv(df)

def test_invalid_numeric_fails():
    df = good_df()
    df.loc[0, "close"] = "not-number"
    with pytest.raises(DataValidationError):
        load_stock_csv(df)

def test_duplicate_symbol_date_fails():
    df = good_df()
    df.loc[1, "date"] = df.loc[0, "date"]
    with pytest.raises(DataValidationError):
        load_stock_csv(df)
