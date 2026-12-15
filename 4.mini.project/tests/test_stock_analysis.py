import pandas as pd
from src.stock_analysis import analyze_symbol, compare_symbols

def frame():
    dates = pd.bdate_range("2024-01-01", periods=260)
    a = pd.DataFrame({"date": dates, "symbol": "AAA", "open": 100., "high": 102., "low": 98., "close": [100+i*.1 for i in range(260)], "volume": 1000})
    b = pd.DataFrame({"date": dates, "symbol": "BBB", "open": 50., "high": 52., "low": 48., "close": [50+i*.05 for i in range(260)], "volume": 2000})
    return pd.concat([a,b], ignore_index=True)

def test_analysis_calculates_return_and_ma():
    result = analyze_symbol(frame(), "AAA")
    assert "daily_return_pct" in result and "moving_average_20" in result
    assert result.attrs["stats"]["observations"] == 260

def test_empty_date_range_returns_empty():
    result = analyze_symbol(frame(), "AAA", "2030-01-01", "2030-02-01")
    assert result.empty

def test_split_like_drop_is_visible_not_silently_adjusted():
    df = frame()
    idx = df.index[(df["symbol"] == "AAA")][130]
    df.loc[idx:, "close"] = df.loc[idx:, "close"] / 2
    result = analyze_symbol(df, "AAA")
    assert result["daily_return_pct"].min() < -40

def test_comparison_returns_two_rows():
    result = compare_symbols(frame(), "AAA", "BBB")
    assert len(result) == 2
