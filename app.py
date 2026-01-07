import streamlit as st
from scanner import run_full_scan  # This connects the two files!
import pandas as pd

st.set_page_config(page_title="2026 Russell Sniper", layout="wide")

st.title("🚀 Russell 2000 Momentum Sniper")
st.sidebar.header("Scanner Settings")

# 1. Exposed Filters
scan_limit = st.sidebar.slider("Number of stocks to scan", 10, 2000, 100)

if st.sidebar.button("Launch Scan"):
    with st.spinner(f"Scanning {scan_limit} stocks... This takes a moment."):
        # 2. Call your actual engine
        df_results = run_full_scan(limit=scan_limit)
        
        if not df_results.empty:
            st.success(f"Found {len(df_results)} potential 10% winners!")
            st.dataframe(df_results, use_container_width=True)
            
            # 3. Add a download button for your daily log
            csv = df_results.to_csv(index=False).encode('utf-8')
            st.download_button("Download Watchlist", csv, "watchlist.csv", "text/csv")
        else:
            st.warning("No matches found with current filters.")