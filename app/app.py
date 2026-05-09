import streamlit as st
import yfinance as yf
import joblib
import sys
import os
import time
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.feature_engineering import add_features

st.set_page_config(page_title="Stock Predictor Pro", page_icon="📈", layout="wide")

# 🎨 PREMIUM THEME CSS
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: #e0e0e0;
    font-family: 'Inter', sans-serif;
}

/* Title */
.main-title {
    font-size: 60px;
    font-weight: 900;
    text-align: center;
    margin-bottom: 20px;
    background: linear-gradient(90deg, #00dbde, #fc00ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -1px;
}

/* Subtitle */
.sub-title {
    font-size: 18px;
    text-align: center;
    color: #a0a0b0;
    margin-bottom: 40px;
}

/* Card */
.card {
    background: rgba(255, 255, 255, 0.03);
    padding: 30px;
    border-radius: 20px;
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.05);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    transition: 0.3s;
    margin-bottom: 25px;
}
.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 40px rgba(0, 219, 222, 0.1);
    border: 1px solid rgba(0, 219, 222, 0.2);
}

/* Metric box */
.metric-box {
    text-align: center;
    padding: 25px;
    border-radius: 15px;
    background: linear-gradient(145deg, rgba(255,255,255,0.05), rgba(0,0,0,0.2));
    border: 1px solid rgba(255, 255, 255, 0.02);
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    transition: 0.3s;
}
.metric-box:hover {
    background: linear-gradient(145deg, rgba(255,255,255,0.08), rgba(0,0,0,0.3));
    transform: scale(1.02);
    border: 1px solid rgba(252, 0, 255, 0.3);
}

.metric-title {
    font-size: 14px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #8a8a9a;
    margin-bottom: 10px;
}

.metric-value {
    font-size: 32px;
    font-weight: 800;
    margin: 0;
}

/* Trend colors */
.up {
    color: #00ffcc;
    text-shadow: 0 0 10px rgba(0, 255, 204, 0.3);
}
.down {
    color: #ff4b5c;
    text-shadow: 0 0 10px rgba(255, 75, 92, 0.3);
}

/* Sidebar styling */
.css-1d391kg {
    background-color: #111119;
}
</style>
""", unsafe_allow_html=True)

# 🔥 TITLE
st.markdown('<div class="main-title">Stock Intelligence Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Next-Generation AI Forecasting & Market Analysis</div>', unsafe_allow_html=True)

# 🧭 SIDEBAR
st.sidebar.markdown("## ⚙️ Control Center")
ticker = st.sidebar.text_input("Enter Stock Symbol", "AAPL", help="e.g., AAPL, TSLA, MSFT")
period_option = st.sidebar.selectbox("Historical Data Period", ["1y", "2y", "5y"])
predict_btn = st.sidebar.button("🚀 Run Prediction", use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### Model Info")
st.sidebar.info("Model: Random Forest Regressor\\n\\nTarget: Next-Day Close Price\\n\\nFeatures: Price, Volatility, MAs")

# 📊 MAIN
if predict_btn:
    with st.spinner("Analyzing market data and generating AI predictions..."):
        time.sleep(1)

        # 1. Fetch Data
        df = yf.download(ticker, period=period_option)
        
        if df.empty:
            st.error(f"Could not fetch data for ticker '{ticker}'. Please check the symbol and try again.")
            st.stop()

        # 🔥 FIX MULTI-INDEX
        df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]

        # 🔥 GET COMPANY NAME
        try:
            stock_info = yf.Ticker(ticker)
            company_name = stock_info.info.get("longName", ticker.upper())
        except:
            company_name = ticker.upper()

        # 🎯 HEADER WITH COMPANY
        st.markdown(f"""
        <div style="text-align:center; margin-bottom:30px;">
            <h2 style="font-size: 36px; font-weight: 700; color: white; margin: 0;">{company_name}</h2>
            <div style="display: inline-block; padding: 5px 15px; background: rgba(255,255,255,0.1); border-radius: 20px; color: #00dbde; font-weight: bold; margin-top: 10px;">{ticker.upper()}</div>
        </div>
        """, unsafe_allow_html=True)

        # 2. Feature engineering
        df_features = add_features(df.copy())
        
        if len(df_features) == 0:
            st.error("Not enough data to generate features. Try a longer period.")
            st.stop()

        # 3. Load Model & Predict
        model_path = "models/model.pkl"
        if not os.path.exists(model_path):
            st.error("Model file not found. Please train the model first by running main.py.")
            st.stop()
            
        model = joblib.load(model_path)

        # Predict for tomorrow using the VERY LATEST row of features (today)
        latest_features = df_features.tail(1)
        
        cols_to_drop = [c for c in ["Target_Close"] if c in latest_features.columns]
        if cols_to_drop:
            latest_features = latest_features.drop(cols_to_drop, axis=1)

        prediction = model.predict(latest_features)[0]
        current_price = float(df["Close"].iloc[-1])
        
        change = prediction - current_price
        percent = (change / current_price) * 100

        trend_icon = "📈" if change > 0 else "📉"
        trend_text = "BULLISH" if change > 0 else "BEARISH"
        trend_class = "up" if change > 0 else "down"
        sign = "+" if change > 0 else ""

        # 📊 METRICS ROW
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-title">Current Price (Close)</div>
                <div class="metric-value">${current_price:.2f}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-title">AI Predicted Price (Tomorrow)</div>
                <div class="metric-value">${prediction:.2f}</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-title">Expected Move {trend_icon}</div>
                <div class="metric-value {trend_class}">{sign}${change:.2f} ({sign}{percent:.2f}%)</div>
                <div style="margin-top: 5px; font-weight: bold; color: {'#00ffcc' if change > 0 else '#ff4b5c'};">{trend_text}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # 📈 INTERACTIVE CHART
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🕯️ Interactive Price Chart & AI Forecast")
        
        # Plotly Candlestick
        fig = go.Figure()
        
        # Last 100 days for better visibility
        plot_df = df_features.tail(100)
        
        fig.add_trace(go.Candlestick(
            x=plot_df.index,
            open=plot_df['Open'],
            high=plot_df['High'],
            low=plot_df['Low'],
            close=plot_df['Close'],
            name='Price'
        ))
        
        # Moving Averages
        fig.add_trace(go.Scatter(x=plot_df.index, y=plot_df['MA10'], line=dict(color='#00dbde', width=2), name='MA 10'))
        fig.add_trace(go.Scatter(x=plot_df.index, y=plot_df['MA50'], line=dict(color='#fc00ff', width=2), name='MA 50'))
        
        # Prediction Point
        next_day = plot_df.index[-1] + timedelta(days=1)
        # Skip weekends heuristically
        if next_day.weekday() >= 5: 
            next_day += timedelta(days=7 - next_day.weekday())
            
        fig.add_trace(go.Scatter(
            x=[plot_df.index[-1], next_day],
            y=[current_price, prediction],
            mode='lines+markers',
            line=dict(color='#00ffcc' if change > 0 else '#ff4b5c', width=3, dash='dash'),
            marker=dict(size=[8, 12], color=['#ffffff', '#00ffcc' if change > 0 else '#ff4b5c']),
            name='AI Forecast'
        ))

        fig.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=40, b=20),
            xaxis_rangeslider_visible=False,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Bottom Row
        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("📌 Model Technicals")
            st.write(f"**10-Day Moving Average:** ${plot_df['MA10'].iloc[-1]:.2f}")
            st.write(f"**50-Day Moving Average:** ${plot_df['MA50'].iloc[-1]:.2f}")
            st.write(f"**20-Day EMA:** ${plot_df['EMA20'].iloc[-1]:.2f}")
            st.write(f"**10-Day Volatility:** {plot_df['Volatility'].iloc[-1]:.4f}")
            st.markdown('</div>', unsafe_allow_html=True)
            
        with c2:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("🧠 Intelligence Engine")
            st.write("Our predictive model uses a Random Forest architecture trained on historical OHLCV data, advanced moving averages, and volatility metrics to project the next trading day's closing price. The prediction incorporates short-term momentum and medium-term trends.")
            st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align: center; margin-top: 50px; color: #666; font-size: 14px;">
    Powered by Advanced Machine Learning • For educational purposes only
</div>
""", unsafe_allow_html=True)