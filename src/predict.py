import joblib

def predict(data):
    model = joblib.load("models/model.pkl")
    return model.predict(data)