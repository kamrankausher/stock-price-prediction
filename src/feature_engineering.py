def add_features(df):
    df["MA10"] = df["Close"].rolling(10).mean()
    df["MA50"] = df["Close"].rolling(50).mean()

    df["Price_Change"] = df["Close"].pct_change()

    df.dropna(inplace=True)
    return df