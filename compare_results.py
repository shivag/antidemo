import duckdb
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

DB_PATH = 'market_pulse.duckdb'

def compare_results():
    print("⚖️  Starting Model Comparison...")
    con = duckdb.connect(DB_PATH)
    
    # 1. Fetch Data
    # We join:
    # - Actuals (stock_history)
    # - Prophet (prophet_forecasts)
    # - TimesFM (timesfm_forecasts)
    # On ticker + date
    
    print("   Fetching and joining datasets...")
    query = """
    SELECT 
        a.ticker,
        CAST(a.date AS DATE) as date,
        a.close as actual,
        p.yhat as prophet_pred,
        t.yhat as timesfm_pred
    FROM stock_history a
    JOIN prophet_forecasts p ON a.ticker = p.ticker AND CAST(a.date AS DATE) = CAST(p.ds AS DATE)
    JOIN timesfm_forecasts t ON a.ticker = t.ticker AND CAST(a.date AS DATE) = CAST(t.ds AS DATE)
    WHERE p.yhat IS NOT NULL AND t.yhat IS NOT NULL
    ORDER BY a.ticker, a.date
    """
    
    df = con.execute(query).df()
    
    if df.empty:
        print("❌ No overlapping data found for comparison. Check dates.")
        return

    # 2. Calculate Metrics
    tickers = df['ticker'].unique()
    
    print("\n🏆 SCORING REPORT (MAE - Lower is Better) 🏆")
    print("-" * 50)
    print(f"{'Ticker':<10} | {'Prophet':<10} | {'TimesFM (AI)':<12} | {'Winner':<10}")
    print("-" * 50)
    
    prophet_wins = 0
    timesfm_wins = 0
    
    for ticker in tickers:
        sub = df[df['ticker'] == ticker].dropna()
        if sub.empty: continue
        
        mae_p = mean_absolute_error(sub['actual'], sub['prophet_pred'])
        mae_t = mean_absolute_error(sub['actual'], sub['timesfm_pred'])
        
        winner = "TimesFM" if mae_t < mae_p else "Prophet"
        if winner == "TimesFM": timesfm_wins += 1
        else: prophet_wins += 1
        
        print(f"{ticker:<10} | {mae_p:.2f}       | {mae_t:.2f}         | {winner}")

    print("-" * 50)
    print(f"\nFINAL SCORE: Prophet {prophet_wins} - {timesfm_wins} TimesFM")
    
    # 3. Visualize a Sample (e.g., NVDA or first ticker)
    sample_ticker = 'NVDA' if 'NVDA' in tickers else tickers[0]
    print(f"\n🎨 Generating Comparison Plot for {sample_ticker}...")
    
    plot_data = df[df['ticker'] == sample_ticker]
    
    plt.figure(figsize=(12, 6))
    plt.plot(plot_data['date'], plot_data['actual'], label='Actual Price', color='black', alpha=0.5, linewidth=2)
    plt.plot(plot_data['date'], plot_data['prophet_pred'], label='Prophet (Statistical)', color='blue', linestyle='--')
    plt.plot(plot_data['date'], plot_data['timesfm_pred'], label='TimesFM (Foundation)', color='purple', linewidth=2)
    
    plt.title(f"Model Showdown: {sample_ticker} Stock Price Prediction")
    plt.xlabel("Date")
    plt.ylabel("Price ($)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    output_file = "comparison_plot.png"
    plt.savefig(output_file)
    print(f"✅ Plot saved to {output_file}")
    
    con.close()

if __name__ == "__main__":
    compare_results()
