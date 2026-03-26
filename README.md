# StockSense — AI-Powered Stock Price Predictor

> Final Year B.Tech Project · Amity University Jharkhand · 2024–25

A full-stack machine learning application that forecasts next-day stock closing prices using a stacked **LSTM (Long Short-Term Memory)** neural network trained on historical OHLCV data enriched with 20+ technical indicators.

---

## Screenshots

| Dashboard | Prediction Panel |
|-----------|-----------------|
| _Run the app to see the live UI_ | _Real-time prediction with change % indicator_ |

---

## Project Structure

```
stock-price-predictor/
│
├── data/
│   ├── raw/                  ← Downloaded CSVs from yfinance (auto-populated)
│   └── processed/            ← Feature-engineered CSVs
│
├── notebooks/
│   ├── 01_data_exploration.ipynb     ← EDA, price distributions, correlations
│   └── 02_model_experiments.ipynb   ← Hyperparameter search, comparisons
│
├── src/
│   ├── data/
│   │   ├── fetch_data.py     ← yfinance wrapper with local caching
│   │   └── preprocess.py     ← Scaling (MinMax) + LSTM sequence creation
│   ├── features/
│   │   └── build_features.py ← SMA, EMA, RSI, MACD, Bollinger Bands, OBV…
│   ├── models/
│   │   ├── lstm_model.py     ← Stacked LSTM with dropout + callbacks
│   │   └── baseline_model.py ← Linear Regression, Ridge, Random Forest
│   └── utils/
│       └── metrics.py        ← RMSE, MAE, MAPE, R², directional accuracy
│
├── app/
│   ├── app.py                ← Flask REST API (6 endpoints)
│   └── templates/
│       └── index.html        ← Dark finance dashboard UI
│
├── saved_models/             ← Trained .keras models + scalers (.pkl)
├── reports/figures/          ← Prediction plots, training curves
│
├── config.py                 ← Central settings (paths, hyperparams)
├── train.py                  ← CLI training script
├── requirements.txt
└── README.md
```

---

## Quickstart

### 1. Clone & install

```bash
git clone https://github.com/yourusername/stock-price-predictor.git
cd stock-price-predictor

python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Train a model

```bash
# Train on Apple (default settings: 2018–2024)
python train.py --ticker AAPL

# Train on Reliance NSE with custom date range
python train.py --ticker RELIANCE.NS --start 2019-01-01 --end 2024-06-01

# More epochs, skip baseline models
python train.py --ticker TSLA --epochs 100 --no-baseline
```

Training will:
- Download and cache historical data
- Engineer 22 technical features
- Train baseline models (Linear, Ridge, Random Forest)
- Train the LSTM with early stopping
- Save model files to `saved_models/`
- Generate prediction plots in `reports/figures/`

### 3. Launch the web app

```bash
python app/app.py
```

Open **http://localhost:5000** in your browser.

---

## Model Architecture

```
Input  →  (seq_len=60, features=22)
           │
         LSTM(128, return_sequences=True)
           │
         Dropout(0.2)
           │
         LSTM(64, return_sequences=False)
           │
         Dropout(0.2)
           │
         BatchNormalization
           │
         Dense(32, relu)
           │
         Dropout(0.1)
           │
         Dense(1, linear)   ← Next-day close price
```

**Optimizer:** Adam (lr=0.001)  
**Loss:** Mean Squared Error  
**Callbacks:** EarlyStopping + ReduceLROnPlateau + ModelCheckpoint

---

## Technical Features Used

| Category | Features |
|----------|----------|
| Moving Averages | SMA 7/21/50, EMA 7/21/50 |
| Momentum | RSI (14), MACD, MACD Signal, MACD Histogram |
| Volatility | Bollinger Band Width, BB %B |
| Volume | OBV, Volume Rate-of-Change, Volume MA20 |
| Price-derived | Daily Return, H-L Range, Open-Close Gap, Log Return, Lag 1/2/5 |

---

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Main dashboard |
| GET | `/api/predict?ticker=AAPL` | Next-day price prediction |
| GET | `/api/history?ticker=AAPL&period=365` | Historical OHLCV + indicators |
| GET | `/api/info/<ticker>` | Company metadata |
| GET | `/api/tickers` | Supported ticker list |
| GET | `/api/metrics/<ticker>` | Saved model evaluation metrics |

---

## Results (Example — AAPL, 2018–2024)

| Model | RMSE | MAE | MAPE | R² | Dir. Acc |
|-------|------|-----|------|----|---------|
| Linear Regression | ~4.2 | ~3.1 | ~1.8% | 0.97 | 52% |
| Ridge Regression | ~4.1 | ~3.0 | ~1.7% | 0.97 | 53% |
| Random Forest | ~3.8 | ~2.6 | ~1.5% | 0.97 | 57% |
| **LSTM (ours)** | **~3.1** | **~2.2** | **~1.2%** | **0.98** | **62%** |

> Note: Results vary by ticker, time period, and market conditions.

---

## Supported Tickers

US Stocks: `AAPL`, `MSFT`, `GOOGL`, `AMZN`, `TSLA`, `NVDA`, `META`, `NFLX`, `JPM`  
Indian Stocks (NSE): `RELIANCE.NS`, `TCS.NS`, `INFY.NS`

To add more tickers, edit `SUPPORTED_TICKERS` in `config.py`.

---

## Tech Stack

- **Python 3.11**
- **TensorFlow / Keras** — LSTM model
- **scikit-learn** — Preprocessing, baseline models
- **pandas / NumPy** — Data manipulation
- **yfinance** — Historical stock data
- **Flask** — REST API backend
- **Chart.js** — Interactive price charts
- **Matplotlib / Seaborn** — Training plots

---

## Limitations & Future Work

- The model predicts next-day close only (single-step ahead)
- Does not incorporate news sentiment or macroeconomic data
- Market regime changes (crashes, bubbles) can hurt model accuracy
- Future improvements: multi-step forecasting, transformer-based model, sentiment analysis integration

---

## Disclaimer

This project is for **educational purposes only**. Stock market predictions are inherently uncertain and this tool should **not** be used for actual investment decisions.

---

## Author

**Kamran**  
B.Tech — Amity University Jharkhand  
[LinkedIn](https://linkedin.com) · [GitHub](https://github.com)
