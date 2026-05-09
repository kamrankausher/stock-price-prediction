import numpy as np

def add_features(df):
    df["MA10"] = df["Close"].rolling(10).mean()
    df["MA50"] = df["Close"].rolling(50).mean()
    df["EMA20"] = df["Close"].ewm(span=20, adjust=False).mean()
    
    df["Price_Change"] = df["Close"].pct_change()
    df["Log_Return"] = np.log(df["Close"] / df["Close"].shift(1))
    df["Volatility"] = df["Log_Return"].rolling(window=10).std()
    
    df.dropna(inplace=True)
    return df