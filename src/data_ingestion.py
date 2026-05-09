import yfinance as yf

def fetch_stock_data(ticker="AAPL"):
    df = yf.download(ticker, period="5y")
    # Flatten MultiIndex columns if present
    df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
    df.to_csv("data/stock_data.csv")
    return df