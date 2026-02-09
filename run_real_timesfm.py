import duckdb
import pandas as pd
import timesfm
import time

DB_PATH = 'market_pulse.duckdb'

def run_real_timesfm():
    print("🌍 Starting REAL Google TimesFM Analysis...")
    con = duckdb.connect(DB_PATH)
    
    # 1. Fetch Data
    print("   Fetching data from DuckDB...")
    query = "SELECT date as ds, close as y, ticker as unique_id FROM stock_history ORDER BY unique_id, ds"
    df = con.execute(query).df()
    
    # Ensure datetime (TimesFM needs pandas timestamp)
    df['ds'] = pd.to_datetime(df['ds'])
    
    # BACKTEST SETUP:
    # We must hide the last 128 days (Model Horizon) so we can compare prediction vs actual.
    # Otherwise we are predicting the unknown future (2025+).
    cutoff_date = df['ds'].max() - pd.Timedelta(days=128)
    print(f"   ✂️ Truncating input at {cutoff_date} for backtesting...")
    
    df_train = df[df['ds'] <= cutoff_date].copy()
    
    # 2. Initialize TimesFM
    # Updated API: Uses TimesFmHparams
    print("   Loading TimesFM Model (this may download weights)...")
    
    # Introspect hparams structure if needed, but standard guess:
    hparams = timesfm.TimesFmHparams(
        backend="cpu", # Force CPU to avoid JAX/Metal issues on Mac for demo safety
        per_core_batch_size=32,
        context_len=512,
        horizon_len=128,
        input_patch_len=32,
        output_patch_len=128,
        num_layers=20,
        model_dims=1280,
        use_positional_embedding=False, # TimesFM 1.0 specific
    )
    
    # Actually, simpler: TimesFm might provide a factory method or default from checkpoint.
    # The README usually says:
    # tfm = timesfm.TimesFm(hparams=timesfm.TimesFmHparams(backend='cpu', ...), checkpoint=timesfm.TimesFmCheckpoint(huggingface_repo_id="google/timesfm-1.0-200m"))
    
    # Let's try the high-level API which is simpler if available, but if __init__ takes hparams directly...
    # Wait, 'timesfm.TimesFm' wrapper usually handles this.
    # If introspection showed (self, hparams, checkpoint), then we must provide them.
    
    # Let's try a safer route: use the PRE-TRAINED default hparams for 200m model.
    # Usually: hparams = timesfm.TimesFmHparams.from_pretrained(...) or similar?
    # No, let's just construct minimal working hparams.
    
    tfm = timesfm.TimesFm(
        hparams=timesfm.TimesFmHparams(
            backend="cpu",
            context_len=512,
            horizon_len=128,
        ),
        checkpoint=timesfm.TimesFmCheckpoint(
            huggingface_repo_id="google/timesfm-1.0-200m-pytorch"
        )
    )

    # 3. Forecast
    print("   Running Zero-Shot Inference...")
    start_time = time.time()
    
    # forecast_on_df
    forecast_df = tfm.forecast_on_df(
        inputs=df_train,
        freq='D',
        value_name='y',
        num_jobs=-1,
    )
    
    elapsed = time.time() - start_time
    print(f"   ✅ Inference finished in {elapsed:.2f} seconds.")
    
    # 4. Process Results
    # TimesFM output columns: unique_id, ds, timesfm (or similar model name column)
    # usually it returns 'timesfm' column or the model name. Let's inspect or standardize.
    # The default output col is usually 'timesfm' or 'mean' depending on config.
    # Let's assume it has 'timesfm' or just rename the prediction column.
    
    # Typically returns: unique_id, ds, <model_name>
    # We will look for the prediction column.
    pred_col = [c for c in forecast_df.columns if c not in ['unique_id', 'ds', 'y']][0]
    forecast_df.rename(columns={pred_col: 'yhat', 'unique_id': 'ticker'}, inplace=True)
    
    forecast_df['model'] = 'TimesFM_Real'
    
    # 5. Save to DuckDB
    print(f"💾 Saving Real TimesFM forecasts to {DB_PATH}...")
    con.execute("CREATE OR REPLACE TABLE timesfm_real_forecasts AS SELECT * FROM forecast_df")
    
    count = con.execute("SELECT COUNT(*) FROM timesfm_real_forecasts").fetchone()[0]
    print(f"✅ Real TimesFM Analysis complete! Generated {count} predictions.")
    con.close()

if __name__ == "__main__":
    run_real_timesfm()
