import yfinance as yf
import duckdb
import pandas as pd
from datetime import datetime, timedelta

# Configuration
DB_PATH = 'market_pulse.duckdb'
TICKERS = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA']
YEARS_BACK = 5

def ingest_data():
    print(f"🚀 Starting ingestion for: {', '.join(TICKERS)}")
    
    # Calculate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=YEARS_BACK*365)
    
    all_data = []

    # Fetch data
    for ticker in TICKERS:
        print(f"   Downloading {ticker}...")
        try:
            # excessive logging from yfinance can be annoying, but useful for debug.
            df = yf.download(ticker, start=start_date, end=end_date, progress=False, multi_level_index=False)
            
            if df.empty:
                print(f"   ⚠️ No data found for {ticker}")
                continue
                
            # Reset index to get Date as a column
            df = df.reset_index()
            
            # Ensure standard columns (yfinance can vary slightly by version)
            # We want: Date, Open, High, Low, Close, Volume
            df['ticker'] = ticker
            
            # Keep only relevant columns and rename for SQL friendliness
            # Note: yfinance output columns are usually Capitalized.
            cols_to_keep = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 'ticker']
            df = df[cols_to_keep]
            df.columns = ['date', 'open', 'high', 'low', 'close', 'volume', 'ticker']
            
            all_data.append(df)
            
        except Exception as e:
            print(f"   ❌ Error downloading {ticker}: {e}")

    if not all_data:
        print("❌ No data downloaded. Exiting.")
        return

    # Combine all dataframes
    final_df = pd.concat(all_data)
    print(f"📊 Total records fetched: {len(final_df)}")

    # Store in DuckDB
    print(f"💾 Saving to {DB_PATH}...")
    con = duckdb.connect(DB_PATH)
    
    # Create table (if not exists) and insert
    # DuckDB can infer schema from Pandas DataFrame wonderfully
    con.execute("CREATE OR REPLACE TABLE stock_history AS SELECT * FROM final_df")
    
    # Verification
    count = con.execute("SELECT COUNT(*) FROM stock_history").fetchone()[0]
    print(f"✅ Ingestion complete! Table 'stock_history' has {count} rows.")
    
    # Preview
    print("\nSample Data:")
    con.execute("SELECT * FROM stock_history LIMIT 3").df().to_string()
    
    con.close()

if __name__ == "__main__":
    ingest_data()
