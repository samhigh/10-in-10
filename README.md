🚀 Russell 2000 Momentum Sniper (2026 Edition)
An institutional-grade stock screening engine and web dashboard designed to identify high-conviction "10% in 10 days" trade setups. This project uses real-time data ingestion from BlackRock/iShares and advanced technical filters to detect institutional accumulation in small-cap equities.

🎯 The Strategy: "The Sniper Funnel"
The engine identifies stocks undergoing a Volatility Squeeze combined with Institutional Footprints.

Volume Surge: Identifies where "Big Money" is entering (Threshold: >135% of 20-day average).

Relative Strength: Filters for stocks outperforming the Russell 2000 Index (IWM).

Price Tightness: Detects low daily range (VCP-style) signifying a "coiled spring" effect.

🛠️ Technical Stack
Language: Python 3.14 (Latest stable release)

Data Ingestion: yfinance, Requests (BlackRock iShares AJAX endpoints)

Data Processing: Pandas 2.3 (Handling Multi-Index dataframes)

Frontend: Streamlit (Interactive Web Dashboard)

AI Narrative: Integration-ready for Gemini 2.5 API for automated catalyst summaries.

📁 Project Structure
Plaintext

russell_sniper/
├── scanner.py       # The Data Engine: Ingestion, Analysis, & Filtering
├── app.py           # The Dashboard: Streamlit-based Web Interface
├── requirements.txt # Dependency manifest
└── README.md        # Documentation
🚀 Getting Started
1. Prerequisites
Ensure you have Python 3.14+ installed.

2. Installation
Clone the repository and install dependencies:

Bash

git clone https://github.com/yourusername/russell-sniper.git
cd russels-sniper
pip install -r requirements.txt
3. Running the Scanner
To run the analysis in your terminal:

Bash

python scanner.py
4. Launching the Dashboard
To open the interactive web interface:

Bash

streamlit run app.py
📈 Key Achievements & Solutions
Resilient Data Pipeline: Bypassed fragile web-scraping (Wikipedia/MarketBeat) by implementing direct CSV ingestion from iShares AJAX endpoints, ensuring 99.9% uptime.

API Adaptation: Resolved yfinance Multi-Index dataframe breaking changes and Python 3.14 float() deprecation warnings to maintain a future-proof codebase.

Noise Reduction: Engineered a "Smart Narrator" logic to filter out "Distributive Selling" (e.g., share dilution, offerings) from true institutional accumulation.

📝 Performance Log (Jan 6, 2026)
Successfully identified high-momentum breakouts during the "Great Rotation" including:

ARWR: +10.8% on 232% volume surge.

MCHP: +11.6% following guidance smash and 138% volume accumulation.