import os
from datetime import date
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from dotenv import load_dotenv

from src.data_loader import load_stock_csv
from src.stock_analysis import analyze_symbol, compare_symbols
from src.groq_service import GroqNarrator, GroqConfigurationError, GroqServiceError
from src.safety_validator import validate_ai_output

load_dotenv()
st.set_page_config(page_title="Stock Price Trend Narrator", page_icon="📈", layout="wide")
st.title("📈 Stock Price Trend Narrator")
st.caption("Understand historical stock movements in plain language.")
st.warning("For learning only, not investment advice.", icon="⚠️")

@st.cache_data
def read_sample():
    return pd.read_csv("data/stock_prices.csv")

uploaded = st.file_uploader("Upload stock_prices.csv", type=["csv"])
try:
    if uploaded is not None:
        raw = load_stock_csv(uploaded)
        st.success("CSV uploaded and validated.")
    else:
        raw = load_stock_csv(read_sample())
        st.info("Showing the included synthetic sample dataset. Upload your own CSV to replace it.")
except Exception as exc:
    st.error(f"Could not load this dataset: {exc}")
    st.stop()

with st.expander("Preview uploaded data", expanded=False):
    st.dataframe(raw.head(20), use_container_width=True)
    st.caption(f"{len(raw):,} valid rows | {raw['symbol'].nunique()} symbols")

symbols = sorted(raw["symbol"].unique().tolist())
if not symbols:
    st.error("No stock symbols were found.")
    st.stop()

st.sidebar.header("Analysis settings")
symbol = st.sidebar.selectbox("Stock symbol", symbols)
min_date, max_date = raw["date"].min().date(), raw["date"].max().date()
date_range = st.sidebar.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

analysis = analyze_symbol(raw, symbol, start_date, end_date)
if analysis.empty:
    st.warning("There are no trading days for this symbol in the selected date range. Choose another range.")
    st.stop()

stats = analysis.attrs["stats"]
st.subheader(f"{symbol} historical overview")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Latest close", f"{stats['latest_close']:.2f}")
k2.metric("Period return", f"{stats['period_return_pct']:.2f}%")
k3.metric("20-day volatility", f"{stats['volatility_20d_pct']:.2f}%")
k4.metric("Average volume", f"{stats['average_volume']:,.0f}")

chart_tab, returns_tab, stats_tab = st.tabs(["Price & moving average", "Daily returns", "Statistics"])
with chart_tab:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=analysis["date"], y=analysis["close"], name="Closing price", mode="lines"))
    fig.add_trace(go.Scatter(x=analysis["date"], y=analysis["moving_average_20"], name="20-day moving average", mode="lines"))
    fig.update_layout(xaxis_title="Date", yaxis_title="Price", hovermode="x unified", legend_title="")
    st.plotly_chart(fig, use_container_width=True)
with returns_tab:
    ret_fig = go.Figure(go.Bar(x=analysis["date"], y=analysis["daily_return_pct"], name="Daily return"))
    ret_fig.update_layout(xaxis_title="Date", yaxis_title="Daily return (%)")
    st.plotly_chart(ret_fig, use_container_width=True)
with stats_tab:
    st.dataframe(pd.DataFrame([stats]).T.rename(columns={0: "Value"}), use_container_width=True)
    st.caption("Volatility is the standard deviation of daily percentage returns over the latest available 20 observations in the selected period; it is not annualized.")

st.subheader("AI trend narrative")
st.caption("The AI describes historical observations only. Numerical values remain in the statistics table.")
if st.button("Generate trend explanation", type="primary"):
    try:
        narrator = GroqNarrator()
        narrative = narrator.trend_narrative(symbol, start_date, end_date, stats, analysis)
        safe, reason = validate_ai_output(narrative)
        if not safe:
            st.error(f"AI response rejected by the safety filter: {reason}")
        else:
            st.session_state["trend_narrative"] = narrative
    except (GroqConfigurationError, GroqServiceError) as exc:
        st.error(str(exc))
if st.session_state.get("trend_narrative"):
    st.write(st.session_state["trend_narrative"])

with st.expander("Explain technical terms"):
    term = st.selectbox("Choose a term", ["Moving average", "Volatility"])
    if st.button("Explain selected term"):
        try:
            explanation = GroqNarrator().explain_term(term)
            safe, reason = validate_ai_output(explanation)
            if safe:
                st.write(explanation)
            else:
                st.error(f"AI response rejected by safety filter: {reason}")
        except (GroqConfigurationError, GroqServiceError) as exc:
            st.error(str(exc))

st.subheader("Compare two symbols")
if len(symbols) < 2:
    st.info("Upload data containing at least two symbols to use comparison.")
else:
    c1, c2 = st.columns(2)
    first = c1.selectbox("First symbol", symbols, index=0)
    second = c2.selectbox("Second symbol", symbols, index=1)
    if first == second:
        st.info("Choose two different symbols.")
    elif st.button("Compare selected symbols"):
        comparison = compare_symbols(raw, first, second, start_date, end_date)
        if comparison.empty:
            st.warning("One or both symbols have no trading days in this date range.")
        else:
            st.dataframe(comparison, use_container_width=True)
            try:
                narrative = GroqNarrator().compare_narrative(comparison)
                safe, reason = validate_ai_output(narrative)
                if safe:
                    st.write(narrative)
                else:
                    st.error(f"AI response rejected by safety filter: {reason}")
            except (GroqConfigurationError, GroqServiceError) as exc:
                st.error(str(exc))

st.divider()
st.caption("Historical data can contain corporate actions, missing observations, and other anomalies. This tool does not adjust for stock splits.")
