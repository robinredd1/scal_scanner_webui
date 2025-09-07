# Scalp Scanner Web UI

A lightweight Flask app you can push to GitHub, then import into Replit. It scans for $2–$40 movers (by default ≥3% vs previous close) and shows a simple web dashboard with mini-charts, plus a one-click detail view that reads candles to produce a "BUY / EXIT / WAIT" quick signal.

## Features
- Finnhub quotes & 1-min candles
- Filters: price between $2 and $40, gain ≥3% (tunable in `config.py` or env)
- Web UI (HTML/JS) with a live table of movers and sparkline mini-charts
- Detail panel with a bigger chart + reasoned quick signal (EMA, VWAP, MACD, RSI, Heikin-Ashi)
- Works pre-market, regular, and after-hours (based on timestamps you request)

## Quick Start (Replit)
1. Create a new Repl from GitHub (after you upload this repo to your GitHub).
2. Ensure the `Secrets`/Environment has `FINNHUB_API_KEY` set (optional — it's embedded in `config.py` per your request, but using an env var is safer).
3. Click **Run**. Replit will install deps and start Flask. Click the web preview to open the dashboard.
4. Paste tickers into the textarea or leave blank to use the default universe.

## Config
Edit `config.py`:
- `PRICE_MIN` = 2.0
- `PRICE_MAX` = 40.0
- `MIN_PCT_CHANGE` default 3.0
- `SCAN_INTERVAL_SEC` default 5s
- `DEFAULT_TICKERS` starter list (edit as you like)

You can override via env as well:
```
PRICE_MIN=2 PRICE_MAX=40 MIN_PCT_CHANGE=3.5 SCAN_INTERVAL_SEC=5 FINNHUB_API_KEY=... python app.py
```

## Notes
- Finnhub free tier has rate limits. The scanner lightly sleeps between calls; consider whittling the universe to the names you care about.
- The "quick signal" is **not** financial advice. It's a heuristic for very short-term momentum and can be noisy.
- If you prefer a pure "Top Gainers" feed from Finnhub, you can swap in the Finnhub U.S. movers endpoint, but the free tier may restrict it.

## Run locally
```
pip install -r requirements.txt
python app.py
# open http://localhost:5000
```
