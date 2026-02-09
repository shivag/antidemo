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
    
    print("   Fetching validation data...")
    # Fetch Actuals
    df_act = con.execute("SELECT ticker, CAST(date AS DATE) as date, close as actual FROM stock_history").df()
    
    # Fetch Predictions
    df_prophet = con.execute("SELECT ticker, CAST(ds AS DATE) as date, yhat as prophet_pred FROM prophet_forecasts").df()
    df_neural = con.execute("SELECT ticker, CAST(ds AS DATE) as date, yhat as neural_pred FROM timesfm_forecasts").df()
    df_real = con.execute("SELECT ticker, CAST(ds AS DATE) as date, yhat as timesfm_real_pred FROM timesfm_real_forecasts").df()
    
    # Merge independently
    m_p = pd.merge(df_act, df_prophet, on=['ticker', 'date'], how='inner')
    m_n = pd.merge(df_act, df_neural, on=['ticker', 'date'], how='inner')
    m_r = pd.merge(df_act, df_real, on=['ticker', 'date'], how='inner')
    
    print(f"   Found overlaps: Prophet={len(m_p)}, Neural={len(m_n)}, RealTimesFM={len(m_r)}")

    # 2. Calculate Metrics per Ticker
    tickers = df_act['ticker'].unique()
    
    print("\n🏆 SCORING REPORT (MAE - Lower is Better) 🏆")
    print("-" * 75)
    print(f"{'Ticker':<8} | {'Prophet':<8} | {'Neural (Proxy)':<14} | {'TimesFM (Real)':<14} | {'Winner':<10}")
    print("-" * 75)
    
    wins = {'Prophet': 0, 'Neural': 0, 'TimesFM': 0}
    
    plot_data = [] # To accumulate for plotting
    
    for ticker in tickers:
        # Calculate MAE for each model (if data exists)
        # PROPHET
        sub_p = m_p[m_p['ticker']==ticker].dropna()
        mae_p = mean_absolute_error(sub_p['actual'], sub_p['prophet_pred']) if not sub_p.empty else 999
        
        # NEURAL
        sub_n = m_n[m_n['ticker']==ticker].dropna()
        mae_n = mean_absolute_error(sub_n['actual'], sub_n['neural_pred']) if not sub_n.empty else 999
        
        # REAL TIMESFM
        sub_r = m_r[m_r['ticker']==ticker].dropna()
        mae_r = mean_absolute_error(sub_r['actual'], sub_r['timesfm_real_pred']) if not sub_r.empty else 999
        
        # Determine winner
        scores = {'Prophet': mae_p, 'Neural': mae_n, 'TimesFM': mae_r}
        # Filter out 999
        valid_scores = {k:v for k,v in scores.items() if v < 900}
        winner = min(valid_scores, key=valid_scores.get) if valid_scores else "N/A"
        
        if winner in wins: wins[winner] += 1
        
        print(f"{ticker:<8} | {mae_p:.2f}     | {mae_n:.2f}           | {mae_r:.2f}           | {winner}")

    print("-" * 75)
    print(f"\nFINAL SCORE: Prophet {wins['Prophet']} - {wins['Neural']} Neural - {wins['TimesFM']} Real TimesFM")
    
    # 3. Visualize a Sample
    sample_ticker = 'NVDA' if 'NVDA' in tickers else tickers[0]
    print(f"\n🎨 Generating 3-Way Comparison Plot for {sample_ticker}...")
    
    # Re-fetch data for plotting to get full timeline
    # We join everything just for this ticker
    # This might have gaps, which is fine for matplotlib
    
    plt.figure(figsize=(12, 6))
    
    # Plot Actuals
    act = df_act[df_act['ticker'] == sample_ticker].sort_values('date')
    # Filter to last 2 years for clarity
    start_plot = act['date'].max() - pd.Timedelta(days=730)
    act = act[act['date'] > start_plot]
    
    plt.plot(act['date'], act['actual'], label='Actual Price', color='black', alpha=0.3, linewidth=3)
    
    # Plot Predictions
    p_data = df_prophet[df_prophet['ticker'] == sample_ticker]
    n_data = df_neural[df_neural['ticker'] == sample_ticker]
    r_data = df_real[df_real['ticker'] == sample_ticker]
    
    plt.plot(p_data['date'], p_data['prophet_pred'], label='Prophet', color='blue', linestyle='--')
    plt.plot(n_data['date'], n_data['neural_pred'], label='Neural (Proxy)', color='purple', alpha=0.7)
    plt.plot(r_data['date'], r_data['timesfm_real_pred'], label='Real TimesFM', color='gold', linewidth=2.5)
    
    plt.title(f"Model Showdown: {sample_ticker} (Real TimesFM vs Proxy vs Prophet)")
    plt.xlabel("Date")
    plt.ylabel("Price ($)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    output_file = "comparison_plot_3way.png"
    plt.savefig(output_file)
    print(f"✅ Plot saved to {output_file}")
    
    con.close()

if __name__ == "__main__":
    compare_results()
