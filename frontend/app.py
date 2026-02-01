# frontend/app.py
import streamlit as st
import requests

st.set_page_config(page_title="Dynamic Pricing Dashboard", layout="centered")
st.title("🇮🇳 AI Dynamic Pricing Engine") # Added India Flag
st.write("Adjust market conditions to see the optimal price (₹) predicted by XGBoost.")

# Sidebar Inputs
st.sidebar.header("Market Conditions")

# Updated range for Rupees (Min ₹100, Max ₹50,000)
competitor_price = st.sidebar.number_input(
    "Competitor Price (₹)", 
    min_value=100.0, 
    max_value=50000.0, 
    value=5000.0, 
    step=100.0
)

demand_score = st.sidebar.slider(
    "Demand Score (1-10)", 
    min_value=1, 
    max_value=10, 
    value=5
)

supply_level = st.sidebar.slider(
    "Supply Level (Inventory)", 
    min_value=0, 
    max_value=100, 
    value=50
)

is_weekend = st.sidebar.selectbox(
    "Is it the Weekend?", 
    options=["No", "Yes"]
)

weekend_flag = 1 if is_weekend == "Yes" else 0

if st.button("🚀 Calculate Optimal Price", use_container_width=True):
    
    payload = {
        "competitor_price": competitor_price,
        "demand_score": demand_score,
        "supply_level": supply_level,
        "is_weekend": weekend_flag
    }
    
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            price = result["optimal_price"]
            
            # Display Result with Rupee Symbol
            st.success(f"✅ Recommended Price: ₹{price:,.2f}") 
            
            diff = price - competitor_price
            if diff > 0:
                st.metric(label="Profit Margin", value=f"₹{diff:,.2f}", delta="Higher")
            else:
                st.metric(label="Discount", value=f"₹{abs(diff):,.2f}", delta="-Lower", delta_color="inverse")
                
        else:
            st.error("Error communicating with the API.")
            
    except requests.exceptions.ConnectionError:
        st.error("🚨 Backend is not running! Please start the FastAPI server first.")