from sklearn.metrics import mean_absolute_error, r2_score

def evaluate(model, X_test, y_test):
    preds = model.predict(X_test)

    print("MAE:", mean_absolute_error(y_test, preds))
    print("R2 Score:", r2_score(y_test, preds))