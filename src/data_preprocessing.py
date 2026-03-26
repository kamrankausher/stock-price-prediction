from sklearn.model_selection import train_test_split

def preprocess(df):
    X = df.drop("Close", axis=1)
    y = df["Close"]

    return train_test_split(X, y, test_size=0.2, shuffle=False)