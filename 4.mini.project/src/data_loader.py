import pandas as pd

REQUIRED_COLUMNS = ["date", "symbol", "open", "high", "low", "close", "volume"]
NUMERIC_COLUMNS = ["open", "high", "low", "close", "volume"]

class DataValidationError(ValueError):
    """Raised when an uploaded stock CSV is invalid."""

def load_stock_csv(source, min_rows=250):
    try:
        df = source.copy() if isinstance(source, pd.DataFrame) else pd.read_csv(source)
    except pd.errors.EmptyDataError as exc:
        raise DataValidationError("The CSV file is empty.") from exc
    except Exception as exc:
        raise DataValidationError(f"Unable to read CSV: {exc}") from exc

    if df.empty:
        raise DataValidationError("The CSV file contains no data rows.")
    df.columns = [str(c).strip().lower() for c in df.columns]
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise DataValidationError("Missing required columns: " + ", ".join(missing))
    df = df[REQUIRED_COLUMNS].copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    if df["date"].isna().any():
        raise DataValidationError("One or more dates are invalid.")
    df["symbol"] = df["symbol"].astype("string").str.strip().str.upper()
    if df["symbol"].isna().any() or (df["symbol"] == "").any():
        raise DataValidationError("Stock symbols cannot be empty.")
    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    if df[NUMERIC_COLUMNS].isna().any().any():
        raise DataValidationError("Price and volume columns must contain valid numbers.")
    if (df[["open", "high", "low", "close"]] <= 0).any().any():
        raise DataValidationError("OHLC prices must be positive.")
    if (df["volume"] < 0).any():
        raise DataValidationError("Volume cannot be negative.")
    if (df["high"] < df[["open", "low", "close"]].max(axis=1)).any():
        raise DataValidationError("High must be at least as large as open, low, and close.")
    if (df["low"] > df[["open", "high", "close"]].min(axis=1)).any():
        raise DataValidationError("Low must be no greater than open, high, and close.")
    if df.duplicated(subset=["date", "symbol"]).any():
        raise DataValidationError("Duplicate date/symbol records were found.")
    if len(df) < min_rows:
        raise DataValidationError(f"At least {min_rows} data rows are required; found {len(df)}.")
    return df.sort_values(["symbol", "date"]).reset_index(drop=True)
