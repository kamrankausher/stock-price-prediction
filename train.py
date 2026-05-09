from src.data_ingestion import fetch_stock_data
from src.feature_engineering import add_features
from src.data_preprocessing import preprocess
from src.model_training import train_model
from src.model_evaluation import evaluate

# Step 1: Load data
df = fetch_stock_data("AAPL")

# Step 2: Add features
df = add_features(df)

# Step 3: Split data
X_train, X_test, y_train, y_test = preprocess(df)

# Step 4: Train model
model = train_model(X_train, y_train)

# Step 5: Evaluate
evaluate(model, X_test, y_test)