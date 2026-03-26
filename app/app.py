import streamlit as st
import yfinance as yf
import joblib
import sys
import os
import time

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.feature_engineering import add_features

st.set_page_config(page_title="Stock Predictor Pro", layout="wide")

# 🎨 NEW PREMIUM THEME
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}

/* Title */
.main-title {
    font-size: 52px;
    font-weight: 900;
    text-align: center;
    margin-bottom: 30px;
    background: linear-gradient(90deg, #00dbde, #fc00ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Card */
.card {
    background: rgba(255,255,255,0.04);
    padding: 25px;
    border-radius: 20px;
    backdrop-filter: blur(12px);
    box-shadow: 0 0 25px rgba(0,0,0,0.5);
    transition: 0.3s;
}
.card:hover {
    transform: scale(1.02);
    box-shadow: 0 0 40px rgba(255,255,255,0.1);
}

/* Metric box */
.metric-box {
    text-align: center;
    padding: 20px;
    border-radius: 15px;
    background: rgba(255,255,255,0.05);
    transition: 0.3s;
}
.metric-box:hover {
    background: rgba(255,255,255,0.1);
}

/* Trend colors */
.up {
    color: #00ffcc;
    font-weight: bold;
}
.down {
    color: #ff4b5c;
    font-weight: bold;
}

/* Button */
button {
    border-radius: 12px !important;
    background: linear-gradient(90deg, #00dbde, #fc00ff) !important;
    color: white !important;
    transition: 0.3s;
}
button:hover {
    transform: scale(1.05);
}
</style>
""", unsafe_allow_html=True)

# 🔥 TITLE
st.markdown('<div class="main-title">🚀 Stock Intelligence Dashboard</div>', unsafe_allow_html=True)

# 🧭 SIDEBAR
st.sidebar.header("⚙️ Controls")
ticker = st.sidebar.text_input("Enter Stock Symbol", "AAPL")
predict_btn = st.sidebar.button("🚀 Run Prediction")

# 📊 MAIN
if predict_btn:
    with st.spinner("Analyzing market data..."):
        time.sleep(1)

        df = yf.download(ticker, period="1y")

        # 🔥 FIX MULTI-INDEX
        df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]

        # 🔥 GET COMPANY NAME
        try:
            stock_info = yf.Ticker(ticker)
            company_name = stock_info.info.get("longName", ticker.upper())
        except:
            company_name = ticker.upper()

        # 🎯 DISPLAY COMPANY NAME
        st.markdown(f"""
        <div style="text-align:center; margin-bottom:10px;">
            <h2 style="background:linear-gradient(90deg,#00dbde,#fc00ff);
            -webkit-background-clip:text;
            -webkit-text-fill-color:transparent;">
            {company_name}
            </h2>
            <p style="color:gray;">({ticker.upper()})</p>
        </div>
        """, unsafe_allow_html=True)

        # Feature engineering
        df = add_features(df)

        model = joblib.load("models/model.pkl")

        latest = df.tail(1).drop("Close", axis=1)
        prediction = model.predict(latest)[0]

        current_price = float(df["Close"].iloc[-1])

        trend = "UP 📈" if prediction > current_price else "DOWN 📉"
        trend_class = "up" if prediction > current_price else "down"

        # 📊 CHART
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📊 Price Trend + Indicators")

        df["MA10"] = df["Close"].rolling(10).mean()
        df["MA50"] = df["Close"].rolling(50).mean()

        cols = [c for c in ["Close", "MA10", "MA50"] if c in df.columns]
        st.line_chart(df[cols])

        st.markdown('</div>', unsafe_allow_html=True)

        # 📊 METRICS
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="metric-box">
                <h4>💰 Current Price</h4>
                <h2>${current_price:.2f}</h2>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="metric-box">
                <h4>🔮 Predicted Price</h4>
                <h2>${prediction:.2f}</h2>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="metric-box">
                <h4>📊 Trend</h4>
                <h2 class="{trend_class}">{trend}</h2>
            </div>
            """, unsafe_allow_html=True)

        # 📈 EXTRA INSIGHT
        change = prediction - current_price
        percent = (change / current_price) * 100

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📌 Prediction Insight")

        st.write(f"Expected Change: **${change:.2f} ({percent:.2f}%)**")

        st.progress(min(abs(percent) / 10, 1.0))

        st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<hr>
<center>⚡ Stock Price Prediction</center>
""", unsafe_allow_html=True)