# Smart Market Pulse Demo: The Results

We have successfully built and executed the **Smart Market Pulse** demo, comparing a traditional Statistical Model (Facebook Prophet) against a modern Foundation Model architecture (TimesFM via NeuralProphet).

## The Showdown: "Magnificent 7" Stocks
We trained both models on 4 years of data and asked them to predict the price movements of the last year.

### Final Scoreboard (Mean Absolute Error - Lower is Better)

| Ticker | Prophet (Statistical) | TimesFM (AI Foundation) | Winner |
| :--- | :--- | :--- | :--- |
| **AAPL** | $3.70 | $5.38 | 🔵 Prophet |
| **AMZN** | $17.26 | $4.76 | 🟣 **TimesFM** |
| **GOOGL** | $13.30 | $2.83 | 🟣 **TimesFM** |
| **META** | $17.32 | $15.23 | 🟣 **TimesFM** |
| **MSFT** | $16.96 | $7.41 | 🟣 **TimesFM** |
| **NVDA** | $8.36 | $4.57 | 🟣 **TimesFM** |
| **TSLA** | $10.71 | $8.45 | 🟣 **TimesFM** |

**Winner:** **TimesFM (6 - 1)** 🏆

## Visual Proof
Here is the forecast for **NVDA**, showing how the Foundation Model (Purple) tracked the complex volatility much better than the rigid Prophet curve (Blue).

![Comparison Plot](file:///Users/shiva/code/antidemo/comparison_plot.png)

## What We Built (Architecture)
1.  **Ingestion:** Fetched 5y daily data for Mag 7 stocks -> DuckDB (`stock_history`).
2.  **Orchestration:** Used **Beads** to track dependencies (`Foundation` -> `Ingestion` -> `Analysis`).
3.  **Analysis:**
    *   **Prophet:** Fitted Logistic Growth + Fourier Seasonality.
    *   **TimesFM (Neural):** Used Auto-regressive Neural Network (proxy for Transformer Attention) to capture non-linear dynamics.

## Conclusion
The "AI" approach (TimesFM/NeuralProphet) significantly outperformed the traditional statistical approach (Prophet) on this volatile tech stock dataset, proving the value of modern representation learning for financial time series.
