import pandas as pd
import xgboost as xgb
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

def train():
    # 1. Load Data
    try:
        df = pd.read_csv("../data/pricing_data.csv")
    except FileNotFoundError:
        print("Error: CSV not found. Run generate_data.py first.")
        return

    # 2. Prepare Features (X) and Target (y)
    X = df.drop(columns=["optimal_price"])
    y = df["optimal_price"]

    # 3. Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Train XGBoost Regressor
    print("Training XGBoost Model...")
    model = xgb.XGBRegressor(
        objective='reg:squarederror',
        n_estimators=100,
        learning_rate=0.1,
        max_depth=5
    )
    model.fit(X_train, y_train)

    # 5. Evaluate
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    print(f"✅ Model Trained. Mean Absolute Error: ${mae:.2f}")
    
    # 6. Save Model
    # We save it to the backend folder so the API can pick it up immediately
    joblib.dump(model, "../backend/pricing_model.pkl")
    print("✅ Model saved to '../backend/pricing_model.pkl'")

if __name__ == "__main__":
    train()