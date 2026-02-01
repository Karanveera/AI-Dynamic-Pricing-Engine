# backend/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
import os

# 1. Initialize the App
app = FastAPI(
    title="Dynamic Pricing Engine API",
    description="Predicts optimal product pricing based on market conditions using XGBoost.",
    version="1.0"
)

# 2. Load the Model
# We check if the file exists to avoid crashing if you haven't run train_model.py
MODEL_PATH = "pricing_model.pkl"

if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully.")
else:
    model = None
    print("⚠️ Warning: Model file not found. Please run train_model.py first.")

# 3. Define Input Schema (Data Validation)
# This ensures users send numbers, not text, for these fields.
class PricingRequest(BaseModel):
    competitor_price: float
    demand_score: int       # 1-10
    supply_level: int       # Inventory count
    is_weekend: int         # 0 or 1

# 4. Define the Prediction Endpoint
@app.post("/predict")
def predict_price(features: PricingRequest):
    if not model:
        raise HTTPException(status_code=500, detail="Model not loaded.")
    
    # Convert incoming JSON to a DataFrame (what XGBoost expects)
    input_data = pd.DataFrame([{
        "competitor_price": features.competitor_price,
        "demand_score": features.demand_score,
        "supply_level": features.supply_level,
        "is_weekend": features.is_weekend
    }])
    
    # Make Prediction
    try:
        prediction = model.predict(input_data)
        optimal_price = float(prediction[0])
        
        return {
            "status": "success",
            "optimal_price": round(optimal_price, 2),
            "currency": "INR"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 5. Root Endpoint (Health Check)
@app.get("/")
def home():
    return {"message": "Dynamic Pricing API is running. Go to /docs to test it."}