# 📈 AI Stock Price Prediction Dashboard  
### ML-Powered Financial Forecasting System

A **production-ready Machine Learning web application** that predicts stock prices using historical data, visualizes trends, and provides **actionable market insights** through an interactive **premium dashboard UI**.

This project demonstrates **real-world ML application** — combining **data engineering, feature modeling, prediction, and visualization** into a single deployable system.

---

## 🚀 Live Application

👉 **https://your-app-name.streamlit.app/**

---

## 📸 Application Preview

<p align="center">
  <img src="screenshots/dashboard.png" width="800"/>
  <br/><br/>
  <img src="screenshots/metrics.png" width="800"/>
  <br/><br/>
  <img src="screenshots/analysis.png" width="800"/>
</p>

---

## 🏗️ System Architecture

1️⃣ User enters stock ticker (e.g., AAPL, TSLA)  
2️⃣ System fetches **historical market data using yfinance**  
3️⃣ Feature engineering generates:
   - Moving averages (MA10, MA50)  
   - Price change trends  

4️⃣ Trained **Machine Learning model predicts next price**  
5️⃣ Results displayed in a **premium interactive dashboard**

---

## ✨ Project Highlights

🔹 End-to-end **Machine Learning pipeline**  
🔹 Real-time data integration (yfinance API)  
🔹 Feature engineering using technical indicators  
🔹 Premium UI (dark theme + neon gradient + glassmorphism)  
🔹 Interactive dashboard with insights  
🔹 Clean modular architecture  
🔹 Fully deployable (Streamlit Cloud)  

---

## 🧠 Problem Statement

Stock market prediction is complex due to:

- Market volatility  
- Non-linear patterns  
- External economic factors  

Traditional systems only visualize data.

This project provides:

👉 **Prediction + Visualization + Insight**

Helping users:
- Understand trends  
- Estimate future prices  
- Make informed decisions  

---

## 📊 Features Used

The model uses:

• Open price  
• High price  
• Low price  
• Close price  
• Volume  

---

## 🧠 Feature Engineering

To improve prediction:

• Moving Average (MA10)  
• Moving Average (MA50)  
• Price Change (%)  

These features capture **trend and momentum behavior**.

---

## 🤖 Machine Learning Model

### Model Used:
- Random Forest Regressor  

### Performance:

- **MAE:** ~6.17  
- **R² Score:** ~0.89  

👉 Indicates strong predictive performance.

---

## 📊 Dashboard Features

✔ Real-time stock data visualization  
✔ Moving averages overlay (MA10, MA50)  
✔ Predicted vs actual comparison  
✔ Trend indicator (UP 📈 / DOWN 📉)  
✔ Prediction insight (percentage change)  
✔ Premium animated UI  

---

## 🖥️ Tech Stack

### 💻 Languages & Frameworks
- Python  
- Streamlit  

### 📊 Data & ML
- Pandas  
- NumPy  
- Scikit-learn  

### 📡 Data Source
- yfinance API  

### 📦 Tools
- Joblib  

---

## ▶️ Run Locally

Clone and run the project:

```bash
git clone https://github.com/YOUR_USERNAME/stock-price-prediction.git
cd stock-price-prediction

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

python main.py

streamlit run app/app.py

The application will be available at:
```
Local URL: http://localhost:8501

☁️ Deployment
🚀 Platform: Streamlit Cloud
🚀 Deployment Steps

1️⃣ Push project to GitHub
2️⃣ Connect repository on Streamlit Cloud
3️⃣ Set app/app.py as entry file
4️⃣ Ensure requirements.txt is correct
5️⃣ Deploy

🎯 Use Cases

✔ Financial data analysis
✔ Stock trend prediction
✔ Machine Learning portfolio
✔ Interview-ready project
✔ Real-time dashboards

🔮 Future Enhancements

• Candlestick chart (TradingView style)
• Multi-stock comparison
• LSTM / Deep Learning model
• Real-time streaming data
• Buy/Sell signal system
• Portfolio analytics dashboard

👤 Author

Kamran Kausher
🎓 Final-year B.Tech Computer Science Student
💡 Data Science | Machine Learning | AI Engineering

## 🌐 **Connect with me:**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?style=plastic&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kamran-kausher-7585b0370)  
[![GitHub](https://img.shields.io/badge/GitHub-%23121011.svg?style=plastic&logo=github&logoColor=white)](https://github.com/kamrankausher)  
[![Email](https://img.shields.io/badge/Email-D14836?style=plastic&logo=gmail&logoColor=white)](mailto:kamrankausher@gmail.com)


---


⭐ This project focuses on practical AI engineering, explainability, clean architecture, and real-world business usability — not just model accuracy.