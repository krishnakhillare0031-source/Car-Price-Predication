import streamlit as st
import pandas as pd
import joblib
from datetime import datetime
from utils import load_custom_css

# Page Configuration must be the first command
st.set_page_config(
    page_title="Predict Car Price",
    page_icon="🚗",
    layout="wide"
)

# Load global custom CSS styling
load_custom_css()

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv("used_car_cleaned.csv")

df = load_data()

# Load Model
@st.cache_resource
def load_model():
    return joblib.load("used_car_price_model.pkl")

model = load_model()

# Hero Header
st.markdown('<div class="plate">VALUATION CALCULATOR</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Predict <span>Car Price</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Enter your vehicle details below. Our machine learning pipeline will run a real-time prediction to estimate the fair market value.</p>', unsafe_allow_html=True)

st.markdown("---")

# Input Form organized into clean layouts
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="section-label">⚙️ Vehicle Specifications</div>', unsafe_allow_html=True)
    
    brand = st.selectbox(
        "Brand Name",
        sorted(df["Brand"].dropna().unique())
    )

    models = sorted(
        df[df["Brand"] == brand]["model"].dropna().unique()
    )

    model_name = st.selectbox(
        "Model Name",
        models
    )

    year = st.number_input(
        "Manufacturing Year",
        min_value=1995,
        max_value=datetime.now().year,
        value=2020,
        step=1
    )
    
    age = datetime.now().year - year

with col2:
    st.markdown('<div class="section-label">🛣️ Usage & History</div>', unsafe_allow_html=True)

    km = st.number_input(
        "Kilometers Driven",
        min_value=0,
        max_value=1000000,
        value=50000,
        step=1000
    )

    transmission = st.selectbox(
        "Transmission Type",
        sorted(df["Transmission"].dropna().unique())
    )

    owner = st.selectbox(
        "Ownership Status",
        sorted(df["Owner"].dropna().unique())
    )

    fuel = st.selectbox(
        "Fuel Type",
        sorted(df["FuelType"].dropna().unique())
    )

st.markdown("---")

# Prediction Execution
if st.button("Calculate Valuation", use_container_width=True):
    
    # Prepare input dataframe matching exact training columns
    input_data = pd.DataFrame({
        "Brand": [brand],
        "model": [model_name],
        "Year": [year],
        "Age": [age],
        "kmDriven": [km],
        "Transmission": [transmission],
        "Owner": [owner],
        "FuelType": [fuel]
    })
    
    try:
        predicted_price = model.predict(input_data)[0]
        
        # Ensure predicted price is positive
        predicted_price = max(0, predicted_price)

        # -----------------------------------
        # Demand Score Calculation (Rule Based)
        # -----------------------------------
        score = 50

        if age <= 3:
            score += 20
        elif age <= 6:
            score += 10

        if km < 40000:
            score += 15
        elif km < 70000:
            score += 10

        if owner.lower().startswith("first"):
            score += 10

        if transmission.lower() == "manual":
            score += 5

        if fuel.lower() in ["petrol", "diesel"]:
            score += 5

        score = min(score, 100)

        # Demand classification
        if score >= 85:
            demand = "🔥 Very High"
            demand_color = "#FFB100"
        elif score >= 70:
            demand = "🟢 High"
            demand_color = "#2FA88A"
        elif score >= 55:
            demand = "🟡 Medium"
            demand_color = "#FFB100"
        else:
            demand = "🔴 Low"
            demand_color = "#FF5C5C"

        # Star Rating
        if score >= 90:
            stars = "★★★★★"
        elif score >= 80:
            stars = "★★★★☆"
        elif score >= 65:
            stars = "★★★☆☆"
        elif score >= 50:
            stars = "★★☆☆☆"
        else:
            stars = "★☆☆☆☆"

        # Price Category classification
        avg_price = df["AskPrice"].mean()
        if predicted_price < avg_price * 0.8:
            category = "💚 Budget Friendly"
        elif predicted_price < avg_price * 1.2:
            category = "💙 Mid-Range Value"
        else:
            category = "💎 Premium Luxury"

        # -----------------------------------
        # Premium Output Dashboard
        # -----------------------------------
        st.markdown(f"""
        <div class="dash-panel">
            <div class="odometer-label">ESTIMATED MARKET VALUATION</div>
            <div class="odometer">₹ {predicted_price:,.0f}</div>
            <div class="range-note">Valuation generated via <b>Scikit-Learn ML Regressor</b>. Accuracy based on active inventory data.</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display secondary statistics in nice styled metric grids
        c1, c2, c3 = st.columns(3)
        
        with c1:
            st.markdown(f"""
            <div class="dash-panel" style="margin-top:0px; padding:15px;">
                <div class="odometer-label">📈 Market Demand</div>
                <div style="font-size:1.5rem; font-weight:600; color:{demand_color};">{demand}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with c2:
            st.markdown(f"""
            <div class="dash-panel" style="margin-top:0px; padding:15px;">
                <div class="odometer-label">⭐ Vehicle Grade</div>
                <div style="font-size:1.5rem; font-weight:600; color:#FFB100; letter-spacing:2px;">{stars}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with c3:
            st.markdown(f"""
            <div class="dash-panel" style="margin-top:0px; padding:15px;">
                <div class="odometer-label">🏷️ Price Tier</div>
                <div style="font-size:1.5rem; font-weight:600; color:#E8E6E1;">{category}</div>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Detailed Recommendation callout boxes
        if score >= 80:
            st.success("💡 **Valuation Insight:** This vehicle has stellar demand metrics (low mileage/recent year). Expect fast sale conversions at close to valuation.")
        elif score >= 60:
            st.warning("💡 **Valuation Insight:** Moderate market demand indicators. Setting a price near or slightly below this value will maximize interest.")
        else:
            st.error("💡 **Valuation Insight:** Market demand indicators are lower for this combination (e.g. higher mileage, multiple owners, or older year). Patience or flexible pricing is suggested.")

        # Show input parameters summary table
        st.markdown('<div class="section-label">📋 Input Summary Log</div>', unsafe_allow_html=True)
        st.dataframe(input_data, use_container_width=True)

    except Exception as e:
        st.error(f"Prediction Calculation Error: {e}")
        st.info("Ensure the ML pipeline model is loaded correctly.")

st.markdown('<div class="footnote">Used Car Predictor Engine • Used Car Prediction Hub</div>', unsafe_allow_html=True)