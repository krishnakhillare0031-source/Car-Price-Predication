import streamlit as st
from utils import load_custom_css

# Page Configuration must be the first Streamlit command
st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load global custom CSS styling
load_custom_css()

# Hero Section using custom styling classes
st.markdown('<div class="plate">AI PRICE ESTIMATOR</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Used Car <span>Valuation Engine</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Welcome to the next-generation valuation platform for pre-owned vehicles. Predict market prices, assess vehicle demand score, and explore insights backed by machine learning models.</p>', unsafe_allow_html=True)

st.markdown("---")

# Main content layout
col1, col2 = st.columns([5, 4])



with col2:
    st.markdown('<div class="section-label">Application Navigation</div>', unsafe_allow_html=True)
    st.markdown("""
    Use the navigation menu in the sidebar to explore the application's core systems:
    
    *   **📊 Dashboard:** Key KPIs, brand distribution, fuel type makeup, and mileage vs price overview.
    *   **📂 Dataset:** Browse, filter, and inspect the raw used car records.
    *   **🚗 Predict Price:** Input a vehicle's specifications to generate a real-time valuation, selling chance, and market demand rating.
    *   **📈 Market Insights:** Deep dive into detailed visualizations exploring trends in brand values, age depreciation, mileage curves, and price brackets.
    *   **👨‍💻 About Model:** Technical overview of the pipeline preprocessing, dataset features, and training statistics.
    """)
    
    st.success("🤖 **System Status:** Model loaded and ready. All prediction queries processed using pre-trained ML pipelines.")

st.markdown('<div class="footnote">Used Car Price Prediction System © 2026. Engineered with Streamlit, Plotly, and Scikit-Learn.</div>', unsafe_allow_html=True)