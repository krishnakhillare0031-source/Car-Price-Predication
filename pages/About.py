import streamlit as st
import pandas as pd
from utils import load_custom_css

st.set_page_config(
    page_title="About",
    page_icon="👨‍💻",
    layout="wide"
)

# Load global custom CSS styling
load_custom_css()

# Hero Header
st.markdown('<div class="plate">TECHNICAL SPECIFICATIONS</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">About the <span>ML Valuation Engine</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Explore the technical pipeline, dataset variables, and regression configuration that powers the predictions.</p>', unsafe_allow_html=True)

st.markdown("---")

col1, col2 = st.columns([5, 4])

with col1:
    st.markdown('<div class="section-label">⚙️ The Prediction Pipeline</div>', unsafe_allow_html=True)
    st.markdown("""
    The system utilizes a structured machine learning pipeline to guarantee zero-error inference, even when inputting brand-new categories or missing information:
    
    1.  **Categorical Preprocessing**: Features like `Brand`, `model`, `Transmission`, `Owner`, and `FuelType` are passed through a `OneHotEncoder` configuration. It automatically maps text levels to numeric coordinates.
    2.  **Numerical Scaling**: Odometer mileage (`kmDriven`) and vehicle age (`Age` / `Year`) are standardized to balance their numeric scales.
    3.  **Regressor Estimator**: Predictions are resolved via an ensemble regressor (e.g. Random Forest/Gradient Boosting Regressor) trained on cleaned historical sales listings.
    4.  **Self-Contained Pipeline**: The model pickle file (`used_car_price_model.pkl`) stores the preprocessor and estimator together inside a scikit-learn `Pipeline` object. This connects data formatting and prediction logic dynamically, ensuring zero code mismatch errors.
    """)
    
    st.markdown('<div class="section-label">📝 Dataset Schema</div>', unsafe_allow_html=True)
    st.markdown("""
    The model is trained on the `used_car_cleaned.csv` dataset, which contains the following features:
    
    *   **Brand**: Manufacturer of the car (e.g. Maruti, Hyundai, Honda).
    *   **model**: Specific vehicle series naming.
    *   **Year / Age**: Manufacturing date and vehicle age in years.
    *   **kmDriven**: Total mileage of the vehicle.
    *   **Transmission**: Gearbox setup (Manual vs Automatic).
    *   **Owner**: Number of previous owners (First, Second, Third, etc.).
    *   **FuelType**: Engine fuel source (Petrol, Diesel, CNG, LPG).
    *   **AskPrice**: The target sale price (predicted variable).
    """)

with col2:
    st.markdown('<div class="section-label">🧠 Model Features Summary</div>', unsafe_allow_html=True)
    
    # Showcase a clean table of inputs/outputs
    features_data = {
        "Feature Name": ["Brand", "model", "Year", "Age", "kmDriven", "Transmission", "Owner", "FuelType"],
        "Type": ["Categorical", "Categorical", "Numerical", "Numerical", "Numerical", "Categorical", "Categorical", "Categorical"],
        "Role": ["Predictor", "Predictor", "Predictor", "Predictor", "Predictor", "Predictor", "Predictor", "Predictor"]
    }
    st.table(pd.DataFrame(features_data))

    st.markdown('<div class="section-label">🎯 Optimization Highlights</div>', unsafe_allow_html=True)
    st.info("""
    *   **Strict Page Caching**: Dataset loading uses `@st.cache_data` and ML model loading uses `@st.cache_resource` to avoid loading overhead during navigation.
    *   **Dynamic Selection Binding**: Models dropdown is linked to the selected Brand, ensuring that users can only select real brand-model pairings.
    *   **Custom Dark Theme**: Styled with a tailored CSS configuration to present statistics with contrast and readability.
    """)

st.markdown('<div class="footnote">Used Car Prediction Pipeline Overview • Used Car Prediction Hub</div>', unsafe_allow_html=True)
