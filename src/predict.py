import yfinance as yf
import joblib
from fastapi import HTTPException
from src.feature_engineering import add_features

def run_prediction(ticker: str, period: str = "5y"):
    try:
        # 1. Data Ingestion
        df = yf.download(ticker, period=period)
        if df.empty:
            raise ValueError(f"No data found for ticker {ticker}")
        
        df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
        
        # 2. Data Preprocessing & Feature Engineering
        df_features = add_features(df.copy())
        if len(df_features) < 10:
            raise ValueError("Not enough data to generate features.")
            
        # Extract features for today to predict tomorrow
        predict_data = df_features.tail(1).copy()
        
        # Drop Target_Close if it exists (it might not be present in fresh data)
        if "Target_Close" in predict_data.columns:
            predict_features = predict_data.drop(columns=["Target_Close"])
        else:
            predict_features = predict_data
            
        # 3. Model Inference
        try:
            model = joblib.load("models/model.pkl")
        except FileNotFoundError:
            raise ValueError("Model file not found. Please run train.py first.")
            
        prediction = model.predict(predict_features)[0]
        
        current_price = float(predict_data["Close"].iloc[0])
        change = prediction - current_price
        percent = (change / current_price) * 100
        
        # 4. Prepare data for the API response
        try:
            stock_info = yf.Ticker(ticker)
            company_name = stock_info.info.get("longName", ticker.upper())
            if not company_name:
                company_name = ticker.upper()
        except:
            company_name = ticker.upper()
            
        # Chart data (last 100 days)
        chart_data = df_features.tail(100).copy()
        chart_data.reset_index(inplace=True)
        if 'index' in chart_data.columns:
            chart_data.rename(columns={'index': 'Date'}, inplace=True)
            
        chart_data['Date'] = chart_data['Date'].astype(str).str.split(' ').str[0]
        chart_records = chart_data[['Date', 'Open', 'High', 'Low', 'Close', 'MA10', 'MA50', 'EMA20', 'Volatility']].to_dict(orient="records")

        return {
            "ticker": ticker.upper(),
            "companyName": company_name,
            "currentPrice": current_price,
            "predictedPrice": float(prediction),
            "change": float(change),
            "changePercent": float(percent),
            "technicalIndicators": {
                "MA10": float(predict_data["MA10"].iloc[0]),
                "MA50": float(predict_data["MA50"].iloc[0]),
                "EMA20": float(predict_data["EMA20"].iloc[0]),
                "Volatility": float(predict_data["Volatility"].iloc[0])
            },
            "chartData": chart_records
        }
    except Exception as e:
        raise ValueError(str(e))