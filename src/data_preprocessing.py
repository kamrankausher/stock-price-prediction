from sklearn.model_selection import train_test_split

def preprocess(df):
    df["Target_Close"] = df["Close"].shift(-1)
    df.dropna(inplace=True)
    
    X = df.drop("Target_Close", axis=1)
    y = df["Target_Close"]

    return train_test_split(X, y, test_size=0.2, shuffle=False)