import os
import yfinance as yf
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestRegressor

# import internal modules
from src.feature_engineering import add_features

app = FastAPI(title="Stock Predictor Pro API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/")
def read_root():
    return FileResponse("frontend/index.html")

@app.get("/api/predict")
def predict_stock(ticker: str = "AAPL", period: str = "5y"):
    try:
        # Fetch data
        df = yf.download(ticker, period=period)
        if df.empty:
            raise HTTPException(status_code=404, detail=f"No data found for ticker {ticker}")
        
        # Flatten columns if multi-index
        df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
        
        # Add features
        df_features = add_features(df.copy())
        if len(df_features) < 10:
            raise HTTPException(status_code=400, detail="Not enough data to generate features.")
            
        # Create Target (shift(-1) means tomorrow's close)
        # We'll use all data except the last row to train
        df_features["Target_Close"] = df_features["Close"].shift(-1)
        
        # Separate the last row for prediction
        predict_data = df_features.tail(1).copy()
        predict_features = predict_data.drop(columns=["Target_Close"])
        
        # Train data
        train_data = df_features.dropna() # Drops the last row because Target_Close is NaN
        
        if len(train_data) < 10:
             raise HTTPException(status_code=400, detail="Not enough training data after feature engineering.")
             
        X_train = train_data.drop(columns=["Target_Close"])
        y_train = train_data["Target_Close"]
        
        # Train model on the fly
        model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
        model.fit(X_train, y_train.values.ravel())
        
        # Predict tomorrow's price
        prediction = model.predict(predict_features)[0]
        
        current_price = float(predict_data["Close"].iloc[0])
        change = prediction - current_price
        percent = (change / current_price) * 100
        
        # Get company info
        try:
            stock_info = yf.Ticker(ticker)
            company_name = stock_info.info.get("longName", ticker.upper())
            if not company_name:
                company_name = ticker.upper()
        except:
            company_name = ticker.upper()
            
        # For charting, get the last 100 days
        chart_data = df_features.tail(100).copy()
        
        # We need to send it as a JSON-friendly format
        chart_data.reset_index(inplace=True)
        # Rename Date column if it's named 'index'
        if 'index' in chart_data.columns:
            chart_data.rename(columns={'index': 'Date'}, inplace=True)
            
        chart_data['Date'] = chart_data['Date'].astype(str).str.split(' ').str[0] # Keep only YYYY-MM-DD
        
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
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("\n🚀 Server is starting! Open your browser and go to: http://127.0.0.1:8000\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)

