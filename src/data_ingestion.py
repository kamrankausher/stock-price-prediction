import yfinance as yf

def fetch_stock_data(ticker="AAPL"):
    df = yf.download(ticker, period="5y")
    df.to_csv("data/stock_data.csv")
    return df