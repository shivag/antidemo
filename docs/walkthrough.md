# Smart Market Pulse: The Results (3-Way Showdown)

We executed a comprehensive battle between three forecasting paradigms on the "Magnificent 7" stocks.

## The Contenders
1.  **Prophet (Statistical):** Facebook's additive model (Curve Fitting).
2.  **NeuralProphet (The "Proxy"):** A simple Auto-Regressive Neural Network, *trained* on the data.
3.  **Google TimesFM (The "Foundation"):** A 200M parameter Transformer, running **Zero-Shot** (no training on this specific data).

## Final Scoreboard (Mean Absolute Error)
*Lower is Better.*

| Ticker | Prophet (Statistical) | Neural (Trained AI) | TimesFM (Zero-Shot AI) | Winner |
| :--- | :--- | :--- | :--- | :--- |
| **AAPL** | 8.17 | **5.38** | 10.03 | 🟣 **Neural** |
| **AMZN** | 9.60 | **4.76** | 16.39 | 🟣 **Neural** |
| **GOOGL**| 9.13 | **2.83** | 62.88 | 🟣 **Neural** |
| **META** | 21.58 | **15.23** | 80.39 | 🟣 **Neural** |
| **MSFT** | 16.24 | **7.41** | 45.60 | 🟣 **Neural** |
| **NVDA** | 10.96 | **4.57** | 24.08 | 🟣 **Neural** |
| **TSLA** | 44.62 | **8.45** | 43.93 | 🟣 **Neural** |

**Champion:** **NeuralProphet (7 - 0)** 🏆

## Analysis & Conclusion
*   **The "Proxy" was the MVP:** Because NeuralProphet was allowed to *train* on the first 4 years of data, it learned the specific volatility signatures of these stocks perfectly.
*   **Zero-Shot is Hard:** Google TimesFM, while powerful, struggled to predict stock prices purely from context without fine-tuning. It came in last for most stocks, likely due to distribution shifts or scale issues (stocks in 2026 are much higher than its 2023 training corpus).
*   **Prophet's Age:** The traditional statistical model was consistently mediocre—better than the uncalibrated Foundation model in some cases, but far worse than the trained Neural Net.

## Visual Proof
Below is the behavior on **NVDA**. Notice how the Purple line (Neural) tracks the actual price closely, while Prophet (Blue) is too smooth and TimesFM (Gold) drifts.

![Comparison Plot](comparison_plot_3way.png)
