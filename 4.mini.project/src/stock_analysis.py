import pandas as pd

def analyze_symbol(df, symbol, start_date=None, end_date=None):
    data = df[df["symbol"].astype(str).str.upper() == str(symbol).upper()].copy()
    if start_date is not None:
        data = data[data["date"] >= pd.Timestamp(start_date)]
    if end_date is not None:
        data = data[data["date"] <= pd.Timestamp(end_date) + pd.Timedelta(days=1) - pd.Timedelta(microseconds=1)]
    data = data.sort_values("date").reset_index(drop=True)
    if data.empty:
        return data
    data["daily_return_pct"] = data["close"].pct_change() * 100
    data["moving_average_20"] = data["close"].rolling(window=20, min_periods=20).mean()
    rolling_returns = data["daily_return_pct"].rolling(window=20, min_periods=2).std()
    stats = {
        "symbol": str(symbol).upper(),
        "observations": int(len(data)),
        "first_date": data["date"].min().strftime("%Y-%m-%d"),
        "last_date": data["date"].max().strftime("%Y-%m-%d"),
        "latest_close": float(data["close"].iloc[-1]),
        "highest_close": float(data["close"].max()),
        "lowest_close": float(data["close"].min()),
        "average_close": float(data["close"].mean()),
        "period_return_pct": float((data["close"].iloc[-1] / data["close"].iloc[0] - 1) * 100),
        "volatility_20d_pct": float(rolling_returns.iloc[-1]) if pd.notna(rolling_returns.iloc[-1]) else 0.0,
        "average_volume": float(data["volume"].mean()),
        "biggest_daily_gain_pct": float(data["daily_return_pct"].max()) if data["daily_return_pct"].notna().any() else 0.0,
        "biggest_daily_decline_pct": float(data["daily_return_pct"].min()) if data["daily_return_pct"].notna().any() else 0.0,
    }
    data.attrs["stats"] = stats
    return data

def compare_symbols(df, first, second, start_date=None, end_date=None):
    rows = []
    for symbol in [first, second]:
        result = analyze_symbol(df, symbol, start_date, end_date)
        if result.empty:
            return pd.DataFrame()
        rows.append(result.attrs["stats"])
    return pd.DataFrame(rows)
