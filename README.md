# 📈 Stock Price Prediction Dashboard

A Machine Learning web application that predicts stock prices using historical data, visualizes trends, and provides market insights through an interactive dashboard.

This project demonstrates a real-world ML application by combining data engineering, feature modeling, prediction, and visualization.

---

## 🏗️ System Architecture

1. **User input**: Enter a stock ticker (e.g., AAPL, TSLA).
2. **Data ingestion**: The system fetches historical market data using `yfinance`.
3. **Feature engineering**: Generates moving averages (MA10, MA50), price change trends, and volatility.
4. **Machine Learning model**: A trained Random Forest model predicts the next day's price.
5. **Dashboard**: Results are displayed in an interactive frontend using Plotly.js.

### Separation of Concerns
- **Data & Model Layer (`src/`)**: Handles data fetching (`yfinance`), preprocessing, feature engineering, and model inference.
- **API Layer (`main.py`)**: A FastAPI backend that serves async REST endpoints for the frontend to consume.
- **Frontend (`frontend/`)**: Pure JavaScript, HTML, and CSS that handles user interaction and real-time visualization with Plotly.js.

---

## 🤖 Machine Learning Model

- **Model Used**: Random Forest Regressor
- **Features Used**: Open, High, Low, Close, Volume, Moving Averages (10 & 50), Volatility.
- **Target**: Next-Day Close Price

---

## 🖥️ Tech Stack

- **Backend**: Python, FastAPI
- **Data & ML**: pandas, NumPy, scikit-learn, yfinance, joblib
- **Frontend**: HTML, CSS, JavaScript, Plotly.js

---

## ▶️ Run Locally

1. Clone the repository:
```bash
git clone https://github.com/kamrankausher/stock-price-prediction.git
cd stock-price-prediction
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3. (Optional) Re-train the model:
```bash
python train.py
```

4. Start the FastAPI server:
```bash
uvicorn main.py:app --reload
```

5. Open your browser and go to:
👉 **http://127.0.0.1:8000**

---

## ☁️ Deployment Note

The previous deployment link was broken because Streamlit Cloud cannot host a FastAPI backend.
To deploy this full-stack application (FastAPI + JS), please use a platform like **Render** or **Railway**:
1. Connect your GitHub repository to Render as a "Web Service".
2. Set the build command to: `pip install -r requirements.txt`
3. Set the start command to: `uvicorn main.py:app --host 0.0.0.0 --port $PORT`

---

## 👤 Author

**Kamran Kausher**

🎓 Final-year B.Tech Computer Science Student  
💡 Data Science | Machine Learning | Software Engineering
