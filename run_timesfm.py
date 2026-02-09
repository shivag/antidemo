import duckdb
import pandas as pd
from neuralprophet import NeuralProphet
import time
import logging

# Set logging to suppress excessive output
logging.getLogger("neuralprophet").setLevel(logging.ERROR)
logging.getLogger("pytorch_lightning").setLevel(logging.ERROR)


DB_PATH = 'market_pulse.duckdb'

def run_timesfm_proxy():
    print("🧠 Starting NeuralProphet (TimesFM Proxy) Analysis...")
    con = duckdb.connect(DB_PATH)
    
    tickers = con.execute("SELECT DISTINCT ticker FROM stock_history").fetchall()
    tickers = [t[0] for t in tickers]
    
    forecasts = []
    
    for ticker in tickers:
        print(f"   Modeling {ticker} using Neural Network...")
        start_time = time.time()
        
        # 1. Fetch Data
        df = con.execute(f"SELECT date as ds, close as y FROM stock_history WHERE ticker = '{ticker}' ORDER BY date").df()
        
        # FIX: Explicitly convert ds to datetime and strip timezone if any, though usually none from DuckDB
        df['ds'] = pd.to_datetime(df['ds']).dt.tz_localize(None)
        
        # 2. Train/Test Split (Last 365 days is test)
        train_df = df[:-365]
        
        # 3. Initialize & Train Model
        # NeuralProphet uses PyTorch under the hood
        # We enable 'ar' (Auto-Regression) to simulate the 'context window' of Transformers
        m = NeuralProphet(
            n_lags=60,            # Look back 60 days (Context Window)
            n_forecasts=1,        # Predict next step (Auto-regressive)
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False,
            epochs=50 # Quick training for demo
        )
        
        # Fit
        metrics = m.fit(train_df, freq="D")
        
        # 4. Predict Future
        # We need to extend the dataframe into the future
        future = m.make_future_dataframe(train_df, periods=365)
        forecast = m.predict(future)
        
        # Keep relevant columns
        # Note: NeuralProphet columns are slightly different: 'yhat1' is typically the forecast
        forecast = forecast[['ds', 'yhat1']]
        forecast.rename(columns={'yhat1': 'yhat'}, inplace=True)
        
        forecast['ticker'] = ticker
        forecast['model'] = 'TimesFM_Proxy'
        
        forecasts.append(forecast)
        
    final_df = pd.concat(forecasts)
    
    # Store Forecasts
    print(f"💾 Saving Neural/TimesFM forecasts to {DB_PATH}...")
    con.execute("CREATE OR REPLACE TABLE timesfm_forecasts AS SELECT * FROM final_df")
    
    count = con.execute("SELECT COUNT(*) FROM timesfm_forecasts").fetchone()[0]
    print(f"✅ Deep Learning Analysis complete! Generated {count} predictions.")
    con.close()

if __name__ == "__main__":
    run_timesfm_proxy()
