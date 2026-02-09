# Architecture Plan: Smart Market Pulse Demo

This document serves as the master blueprint for the "Smart Market Pulse" system. It details the system architecture, the theoretical basis for our comparison (Before vs. After), and the engineering implementation plan.

## 1. System Engineering Architecture
The system follows a linear ingestion pipeline that branches into parallel analysis tracks, converging on a final comparative dashboard.

![System Architecture](/Users/shiva/.gemini/antigravity/brain/e7249b0b-9072-4ae7-a69c-2992f7a97ce4/market_pulse_architecture_v2_1770668419107.png)

### The Pipeline
1.  **Ingestion Layer:**
    *   **Source:** Yahoo Finance (`yfinance`) API. Targeted at "Magnificent 7" stocks for high volatility/volume data.
    *   **Mechanism:** Python script fetches 5-year OHLCV history.
    *   **Storage:** `DuckDB`. A serverless, columnar SQL database perfectly suited for OLAP (analytics) on time-series data. Data is stored in a `stock_history` table.
2.  **Analysis Layer (The Core):**
    *   **Track A (Statistical):** Prophet queries DuckDB, fits an additive model to the first 4 years, and projects year 5.
    *   **Track B (Foundation Model):** TimesFM queries the same data, tokenizes it into patches, and uses a pre-trained Transformer to predict year 5 *zero-shot*.
3.  **Visualization Layer:**
    *   A Python script joins the `actual` vs `predicted_prophet` vs `predicted_timesfm` data.
    *   It calculates error metrics (MAE/MSE) and renders a comparative plot.

---

## 2. Model Theory: Deep Mathematical Divergence

We are comparing two fundamentally different approaches to the same problem: **Decomposition vs. Representation Learning**.

![Mathematical Abstract: Additive vs Attention](/Users/shiva/.gemini/antigravity/brain/e7249b0b-9072-4ae7-a69c-2992f7a97ce4/model_math_abstract_bw_1770669378139.png)

### The "Before": Facebook Prophet (Additive Decomposition)
**Mathematical Basis:** Generalized Additive Models (GAMs).
Prophet assumes the time series $y(t)$ is a summation of independent components. It does not "learn" dynamics; it *fits* predefined curves.

$$
y(t) = g(t) + s(t) + h(t) + \epsilon_t
$$

#### 1. Trend $g(t)$: The Backbone
Prophet models non-periodic changes using a **Piecewise Logistic Growth** model.
$$
g(t) = \frac{C}{1 + \exp(-k(t - m))}
$$
*   Where $C$ is capacity, $k$ is growth rate, and $m$ is offset.
*   **The Crux:** It detects "Changepoints" ($t_j$) where the growth rate $k$ shifts abruptly (e.g., a stock market correction). It fits these linear segments to the data.

#### 2. Seasonality $s(t)$: The Rhythm
Prophet approximates repeating cycles using a **Fourier Series**.
$$
s(t) = \sum_{n=1}^N \left( a_n \cos\left(\frac{2\pi n t}{P}\right) + b_n \sin\left(\frac{2\pi n t}{P}\right) \right)
$$
*   For yearly data ($P=365.25$), it sums $N$ sine and cosine waves to mimic the annual shape.
*   **Limitation:** This assumes the seasonal shape is *constant* over time. If the "summer dip" changes shape in 2024 vs 2020, Prophet fails to adapt well.

#### 3. Holidays $h(t)$: The Spikes
modeled as a matrix of indicator functions (0 or 1) for specific dates, with a learned Gaussian impact parameter $\kappa$.

---

### The "After": Google TimesFM (Transformer Attention)
**Mathematical Basis:** Sequence-to-Sequence Modeling via Self-Attention.
TimesFM treats time series as a sequence of "tokens" and learns the conditional probability distribution of the next token given the history.

$$
P(y_{t+1} | y_{1:t})
$$

#### 1. Patching (Tokenization)
Instead of processing individual points $y_t$, TimesFM aggregates them into **Patches** $p_i$ of length $L$ (e.g., 32 points). This reduces the sequence length and captures local semantic meaning (like a "word").
$$
\text{Series } Y \rightarrow [p_1, p_2, \dots, p_N] \quad \text{where } p_i \in \mathbb{R}^L
$$

#### 2. The Transformer Layer (Self-Attention)
The core engine is the **Multi-Head Self-Attention** mechanism. For a query patch $Q$, it calculates relevance scores against all key patches $K$ to fetch value patches $V$.
$$
\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$
*   **Why this wins:** Unlike Prophet's fixed Fourier cycles, Attention is dynamic.
*   It can learn: *"If patch $p_{t-10}$ (3 months ago) showed high volatility AND patch $p_{t-1}$ (yesterday) was flat, THEN predict a spike."*
*   Prophet cannot model this conditional dependency ($A \text{ AND } B \Rightarrow C$). It only knows "It is December, so spike."

#### 3. Zero-Shot Generalization
TimesFM fits its parameters ($\theta$) on a massive corpus $\mathcal{D}$ of 100B+ diverse time points.
$$
\theta^* = \operatorname*{argmin}_\theta \sum_{Y \in \mathcal{D}} -\log P_\theta(Y)
$$
Because it has seen virtually every standard time-series pattern (linear trends, exponential decay, chaotic oscillation) during pre-training, it can **transfer** this knowledge to our stock data without updating $\theta$ (Zero-Shot).

### Summary: Why TimesFM can beat Prophet
| Feature | Prophet (Statistical) | TimesFM (Foundation Model) |
| :--- | :--- | :--- |
| **Assumption** | Future = Sum of Past Cycles | Future = Complex Function of History |
| **Dependencies** | None (Points are independent given components) | **Long-term** (Attention finds distant correlations) |
| **Adaptability** | Rigid (Fixed Seasonality) | **Fluid** (Context-aware prediction) |
| **Best Use** | Sales Forecasting (Strong Cycles) | Financial Markets (Complex, Non-linear) |

---

## 3. Engineering Implementation Plan
We will execute this plan using **Beads** to track dependencies.

### Phase 1: Ingestion
*   **Task:** `antidemo-fkn`
*   **Script:** `ingest_data.py`
*   **Details:** Fetch `['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA']` (5y history) -> DuckDB.

### Phase 2: Analysis (Parallel)
*   **Task:** `antidemo-wyx` (Prophet)
    *   **Script:** `run_prophet.py`
    *   **Details:** Train on 4y, predict 1y. Log results to `prophet_forecasts` table.
*   **Task:** `antidemo-6f8` (TimesFM)
    *   **Script:** `run_timesfm.py`
    *   **Details:** Zero-shot inference on same 1y window. Log results to `timesfm_forecasts` table.

### Phase 3: Validation
*   **Task:** `antidemo-xn5`
*   **Script:** `compare_results.py`
*   **Details:** Calculate MAE/MSE. Generate `comparison_plot.png`.
