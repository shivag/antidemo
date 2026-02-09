import duckdb
import pandas as pd
from prophet import Prophet
import time

DB_PATH = 'market_pulse.duckdb'

def run_prophet():
    print("🔮 Starting Prophet Analysis...")
    con = duckdb.connect(DB_PATH)
    
    # 1. Fetch training data (All except last 365 days)
    # real-world hack: typically we split by time.
    # We will just take 'AAPL' for this demo to keep it fast, or loop all?
    # Let's loop all.
    
    tickers = con.execute("SELECT DISTINCT ticker FROM stock_history").fetchall()
    tickers = [t[0] for t in tickers]
    
    forecasts = []
    
    for ticker in tickers:
        print(f"   Modeling {ticker}...")
        start_time = time.time()
        
        # Get data
        df = con.execute(f"SELECT date as ds, close as y FROM stock_history WHERE ticker = '{ticker}' ORDER BY date").df()
        
        # Split Train/Test (Last 365 days is test)
        train_df = df[:-365]
        
        # 2. Fit Prophet
        # Daily seasonality is auto, but stock markets have weekly patterns (closed weekends)
        m = Prophet(daily_seasonality=True) 
        m.fit(train_df)
        
        # 3. Predict Future (365 days)
        future = m.make_future_dataframe(periods=365)
        forecast = m.predict(future)
        
        # Keep only relevant columns
        forecast = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]
        forecast['ticker'] = ticker
        forecast['model'] = 'Prophet'
        forecast['runtime_seconds'] = time.time() - start_time
        
        forecasts.append(forecast)
        
    final_df = pd.concat(forecasts)
    
    # Store Forecasts
    print(f"💾 Saving Prophet forecasts to {DB_PATH}...")
    con.execute("CREATE OR REPLACE TABLE prophet_forecasts AS SELECT * FROM final_df")
    
    count = con.execute("SELECT COUNT(*) FROM prophet_forecasts").fetchone()[0]
    print(f"✅ Prophet Analysis complete! Generated {count} predictions.")
    con.close()

if __name__ == "__main__":
    run_prophet()
