import pandas as pd
import numpy as np
import os

# Create 5000 rows
np.random.seed(42)
rows = 5000

data = {
    # Competitor Price: ₹2000 to ₹20,000
    "competitor_price": np.random.uniform(2000, 20000, rows).round(2),
    "demand_score": np.random.randint(1, 11, rows),
    "supply_level": np.random.randint(1, 100, rows),
    "is_weekend": np.random.choice([0, 1], rows)
}

df = pd.DataFrame(data)

# Logic: Price logic scaled for Rupees
# We assume demand adds more value in absolute terms now
df["optimal_price"] = (
    df["competitor_price"] 
    + (df["demand_score"] * 50)   # High demand adds ₹50-₹500
    - (df["supply_level"] * 10)   # High supply drops price by ₹10-₹1000
    + np.random.normal(0, 100, rows) # Add noise of ±₹100
).round(2)

# Save to the sibling 'backend' directory
output_path = os.path.join("..", "backend", "pricing_data.csv")
df.to_csv(output_path, index=False)

print(f"✅ Created 5,000 rows of INR data at: {os.path.abspath(output_path)}")