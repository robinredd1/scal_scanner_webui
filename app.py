from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os, time
from typing import List, Dict
from config import DEFAULT_TICKERS, PRICE_MIN, PRICE_MAX, MIN_PCT_CHANGE, SCAN_INTERVAL_SEC
from scanner import scan_symbols, fetch_candles, market_session_bounds, now_ts, minutes_ago
from strategies import quick_signal

app = Flask(__name__, static_folder="static", static_url_path="/static")
CORS(app)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.get("/api/settings")
def settings():
    return jsonify({
        "price_min": PRICE_MIN,
        "price_max": PRICE_MAX,
        "min_pct_change": MIN_PCT_CHANGE,
        "scan_interval_sec": SCAN_INTERVAL_SEC,
        "default_universe_count": len(DEFAULT_TICKERS)
    })

@app.post("/api/scan")
def scan():
    data = request.get_json(force=True) or {}
    symbols = data.get("symbols") or DEFAULT_TICKERS
    # Dedup & sanitize
    clean = []
    for s in symbols:
        s = s.strip().upper()
        if s and s.isascii() and s not in clean:
            clean.append(s)
    movers = scan_symbols(clean)
    return jsonify({"movers": movers})

@app.post("/api/candles")
def candles():
    data = request.get_json(force=True) or {}
    symbol = data.get("symbol")
    resolution = data.get("resolution", "1")  # 1-min default
    span_minutes = int(data.get("span_minutes", 90))
    if not symbol:
        return jsonify({"error": "symbol required"}), 400
    to_ts = now_ts()
    frm_ts = minutes_ago(span_minutes)
    c = fetch_candles(symbol, resolution=resolution, frm=frm_ts, to=to_ts)
    sig = quick_signal({"t": c.get("t", []), "o": c.get("o", []), "h": c.get("h", []), "l": c.get("l", []), "c": c.get("c", []), "v": c.get("v", [])})
    return jsonify({"candles": c, "signal": sig})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
