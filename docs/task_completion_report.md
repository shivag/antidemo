# Smart Market Pulse: Task List

## Phase 1: Foundation & Setup
- [x] **Project Scoping**: Define Magnificent 7 tickers & DuckDB storage.
- [x] **Environment**: Upgrade to Python 3.11 for TimesFM compatibility.
- [x] **Data Ingestion**: Fetch 5y history via yfinance (`ingest_data.py`).

## Phase 2: Design & Theory
- [x] **Architecture**: Create System Diagram (`market_pulse_architecture_v2.png`).
- [x] **Math Theory**: Document Prophet vs Attention mechanisms (`model_theory.md`).
- [x] **Visuals**: Generate minimal B&W schematics.

## Phase 3: Implementation (The "Proxy")
- [x] **Prophet Model**: Implement baseline statistical forecast (`run_prophet.py`).
- [x] **NeuralProphet**: Implement AR-Net proxy for deep learning (`run_timesfm.py`).
- [x] **Results**: Generate initial 2-way comparison (Proxy wins).

## Phase 4: The Pivot (Real TimesFM)
- [x] **Dependency Hell**: Fix TimesFM API breaking changes (v1.0).
- [x] **Checkpoint Hunt**: Locate hidden PyTorch weights in `google/timesfm-1.0-200m-pytorch`.
- [x] **Backtesting**: Implement truncation logic to validate Zero-Shot performance.
- [x] **Execution**: Successfully run 200M parameter foundation model.

## Phase 5: Final Deliverables
- [x] **3-Way Showdown**: Generate comparison report & plot (`comparison_plot_3way.png`).
- [x] **Documentation**: Create `project_evolution.md` chronological summary.
- [x] **Visuals**: Generate Project Timeline Gantt Chart (`project_timeline.png`).
- [x] **Handoff**: Commit all code and artifacts to Git.
