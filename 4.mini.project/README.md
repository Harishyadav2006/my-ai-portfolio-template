# Stock Price Trend Narrator

A Streamlit learning application that summarizes historical stock-price behaviour using Pandas and the Groq API. It is not investment advice and does not forecast prices.
App Link:https://my-ai-portfolio-template-3i88jfedevchjw9appavssm.streamlit.app/
## Features
- CSV upload and validation (minimum 250 rows)
- Daily percentage returns, 20-observation moving average, rolling volatility, and largest daily movements
- Interactive price, moving-average, and daily-return charts
- Groq-generated historical narrative and beginner-friendly term explanations
- Two-symbol historical comparison
- Output safety filter and visible educational disclaimer

## Dataset
`data/stock_prices.csv` is synthetic demonstration data for three sample symbols. Each symbol has 260 business-day records. It is not real market data.

Required columns: `date,symbol,open,high,low,close,volume`.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Edit `.env` and set your own `GROQ_API_KEY`. Never commit `.env`.

## Run
```bash
streamlit run app.py
```
The sample dashboard and Pandas analytics work without a Groq key. AI actions require a valid key.

## AI workflow and prompts
The app calculates all metrics locally with Pandas. Only a compact statistics dictionary and up to five recent observations are sent to Groq for a trend narrative. The full CSV is never sent. Prompt files are in `prompts/`. Model default: `llama-3.3-70b-versatile` (configurable with `GROQ_MODEL`).

The narrative is instructed not to include numbers; the statistics table remains the source of numerical values. The safety validator rejects prohibited terms and numeric claims. This strict scan can reject harmless explanatory wording as well as unsafe wording; rejected output is not displayed.

## Metric definitions
- Daily return: percentage change in closing price from the previous available trading observation for that symbol.
- 20-day moving average: rolling arithmetic mean of the latest 20 closing-price observations.
- 20-day volatility: rolling sample standard deviation (`ddof=1`) of daily percentage returns over the latest 20 available return observations; not annualized.
- Period return: first-to-last closing-price percentage change in the selected period.
- Biggest daily gain/decline: maximum/minimum daily percentage return in the selected period.

The app does not adjust for stock splits or other corporate actions. A sudden large move is shown as an observed price change and should be interpreted cautiously.

## Testing
Run:
```bash
pytest -q
```
`test-log.md` records the test cases and the latest local test run. Re-run tests after changing code.

## Prompt improvement experiment
Baseline prompt: asks for a beginner-friendly historical summary and explicitly prohibits advice and forecasts.
Improved prompt: additionally requires the model to avoid digits/numerical claims, use only supplied verified statistics, and describe uncertainty when evidence is limited. The output validator enforces the no-number rule. This is a design improvement; its effect on actual Groq response quality must be evaluated with the same test inputs and recorded after API-backed testing. No live-model improvement result is claimed here.

## Streamlit Community Cloud deployment
1. Push this folder to a GitHub repository.
2. In Streamlit Community Cloud, create an app from that repository and select `app.py`.
3. In the app's Advanced settings / Secrets, add:
   ```toml
   GROQ_API_KEY = "your_real_key"
   GROQ_MODEL = "llama-3.3-70b-versatile"
   ```
4. Deploy and test sample-data analytics and AI actions.
5. Add the actual deployed URL here: **Live app link: [add after deployment]**.

## Security and responsible use
- Keep `.env` and `.streamlit/secrets.toml` out of Git.
- Use Streamlit Secrets in deployment.
- This tool describes historical data only. It does not recommend trades or predict prices.
- Do not upload personal or confidential data.
