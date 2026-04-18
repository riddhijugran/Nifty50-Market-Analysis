import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# 1. AUTOMATION: List of 10 major Indian companies
tickers = [
    'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'ICICIBANK.NS', 'INFY.NS', 
    'BHARTIARTL.NS', 'SBIN.NS', 'LICI.NS', 'ITC.NS', 'HINDUNILVR.NS'
]

print("Fetching latest market data... please wait.")

# 2. BIGGER DATASET: Pulling 1 year of data
# We add 'dropna' to remove any rows where data is missing
raw_data = yf.download(tickers, period='1y')['Close']
data = raw_data.dropna()

# 3. SAFETY CHECK: Ensure we actually have data before calculating
if data.empty:
    print("Error: No data found. Check your internet or ticker symbols.")
else:
    # 4. AUTOMATED LOGIC: Calculate Risk (Volatility)
    volatility = data.pct_change().std() * 100
    
    # 5. BUSINESS REPORT (The Hybrid Analyst part)
    print("\n" + "="*40)
    print("   AUTOMATED NIFTY TOP 10 REPORT")
    print("="*40)
    print(f"Total Companies Analyzed: {len(data.columns)}")
    print(f"Market Leader (Highest Price): {data.iloc[-1].idxmax()}")
    print(f"Highest Risk Stock (Volatility): {volatility.idxmax()}")
    print("="*40)

    # 6. VISUALIZATION: Plotting the Top 5 to keep the graph readable
    top_5_by_price = data.iloc[-1].nlargest(5).index
    data[top_5_by_price].plot(figsize=(12, 6))

    plt.title('Top 5 Indian Value Drivers (Automated Analysis)')
    plt.ylabel('Price in ₹')
    plt.xlabel('Date')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend(title="Company Ticker")
    plt.tight_layout()
    plt.savefig('automated_analysis_graph')
    