from sklearn.ensemble import RandomForestRegressor
import joblib

def train_model(X_train, y_train):
    model = RandomForestRegressor(n_estimators=200, max_depth=10, random_state=42)
    model.fit(X_train, y_train.values.ravel())

    joblib.dump(model, "models/model.pkl")
    return model