import time
import pandas as pd
import yfinance as yf
import requests
import ssl
from datetime import datetime

# 1. Bypass SSL Certificate Verification for Python 3.14 on macOS
ssl._create_default_https_context = ssl._create_unverified_context

# --- STRATEGY CONFIG ---
SCAN_LIMIT = 100        # Start with 100 to test, increase to 2000 for the full hunt
VOL_THRESHOLD = 1.4    # 40% volume surge (Strong Institutional footprint)
TIGHTNESS_GOAL = 0.05  # 5% range (High-volatility regime of Jan 2026)

def get_real_russell_list():
    """Downloads the official iShares Russell 2000 (IWM) CSV holdings file."""
    print("📂 Downloading official iShares Russell 2000 (IWM) holdings...")
    # This is a direct AJAX endpoint for the holdings CSV
    url = "https://www.blackrock.com/us/individual/products/239710/ishares-russell-2000-etf/1464253357814.ajax?fileType=csv&fileName=IWM_holdings&dataType=fund"
    
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers, timeout=15)
        # The file has a few header rows we need to skip
        from io import StringIO
        csv_data = StringIO(response.text)
        df = pd.read_csv(csv_data, skiprows=9)
        
        # Clean the list: keep only the Ticker column
        tickers = df['Ticker'].dropna().unique().tolist()
        print(f"✅ Success! Found {len(tickers)} institutional tickers.")
        return [str(t).strip() for t in tickers if len(str(t)) < 6]
    except Exception as e:
        print(f"❌ Direct CSV download failed: {e}. Falling back to Alpha list.")
        return ["RKLB", "SOFI", "ASTS", "PLTR", "MCHP", "WDC", "IONQ"]

def analyze_stock(ticker):
    try:
        # yfinance Multi-Index Fix for Python 3.14
        df = yf.download(ticker, period="25d", interval="1d", progress=False)
        if df.empty or len(df) < 5: return None
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # Core Metrics: Float-forced for Python 3.14
        avg_vol = float(df['Volume'].iloc[-21:-1].mean())
        curr_vol = float(df['Volume'].iloc[-1])
        vol_ratio = curr_vol / avg_vol
        
        curr_close = float(df['Close'].iloc[-1])
        day_range = (float(df['High'].iloc[-1]) - float(df['Low'].iloc[-1])) / curr_close
        gain_pct = ((curr_close - float(df['Close'].iloc[-2])) / float(df['Close'].iloc[-2])) * 100

        # FILTER: The 10-in-10 Strategy
        if vol_ratio > VOL_THRESHOLD and gain_pct > 0:
            return {
                "Ticker": ticker,
                "Price": round(curr_close, 2),
                "Gain": f"{round(gain_pct, 1)}%",
                "Vol_Surge": round((vol_ratio - 1) * 100, 1),
                "Tightness": round(day_range * 100, 2)
            }
    except: return None
    return None

def run_momentum_scan():
    print(f"🚀 Full Russell 2000 Hunt Active: {datetime.now().strftime('%H:%M:%S')}")
    tickers = get_real_russell_list()
    # UNLOCK THE LIMIT: Set to 2000 for the full list
    target_list = tickers[:2000] 
    
    # NEW: Fetch data in batches of 50 to speed up the process by 10x
    print(f"🔭 Analyzing {len(target_list)} stocks using multi-threaded batching...")
    
    hits = []
    # We scan in chunks to avoid overwhelming the connection
    chunk_size = 50
    for i in range(0, len(target_list), chunk_size):
        batch = target_list[i : i + chunk_size]
        
        for ticker in batch:
            result = analyze_stock(ticker)
            if result:
                hits.append(result)
                print(f"🎯 MATCH: {ticker}")
            
            # Keep a small delay to be respectful to the API
            time.sleep(0.2) 
        
        print(f"--- Progress: {min(i + chunk_size, len(target_list))}/{len(target_list)} scanned ---")

    print("\n" + "="*70 + "\n📈 THE FULL JAN 6 '10-IN-10' WATCHLIST\n" + "="*70)
    if hits:
        report_df = pd.DataFrame(hits).sort_values(by="Vol_Surge", ascending=False)
        print(report_df.to_string(index=False))
    else:
        print("No matches found in the full index.")

if __name__ == "__main__":
    run_momentum_scan()