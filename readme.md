**Automated Indian Equity Risk & Performance Analytics**
This project is an automated financial intelligence pipeline designed to track, analyze, and visualize the performance of the NIFTY 50—India’s flagship stock market index. Instead of relying on static spreadsheets, this tool uses live API integration to fetch real-time market data, calculate key business metrics like volatility (risk), and generate executive-level visual reports.

# Business Value
In a real-world analyst role, manual data entry is a bottleneck. This project demonstrates the ability to:
 *Automate Data Collection:* Replaces manual downloads with a scalable Python-to-API connection.
 *Assess Risk Quantitatively:* Uses statistical methods (Standard Deviation) to rank stock volatility.
 *Drive Decision-Making:* Provides a clear, data-backed summary of market leaders and laggards.

# Technical Stack
 Language: Python 3.x
 Libraries: * Pandas: Data manipulation and cleaning.
     YFinance: Real-time financial data extraction.
      Matplotlib & Seaborn: Data visualization.
 Data Source: Yahoo Finance (NSE Tickers).

# Key Features
 *Dynamic Multi-Ticker Support:* Currently tracks the Top 10 NIFTY 50 giants (Reliance, TCS, HDFC Bank, etc.) but can be scaled to 500+ tickers with a single line change.
 *Volatility Engine:* Automatically calculates the daily percentage change and standard deviation to identify the most "volatile" (riskiest) assets.
 *Automated Cleaning:* Implements logic to handle missing values (NaN) and ensure calculations are performed on clean, verified datasets.
*Time-Series Visualization:* Generates a 12-month rolling trend chart to compare growth across different sectors (IT vs. Banking vs. Energy).

