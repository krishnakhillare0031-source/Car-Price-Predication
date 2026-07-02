import streamlit as st
import pandas as pd
from utils import load_custom_css

st.set_page_config(
    page_title="Dataset",
    page_icon="📂",
    layout="wide"
)

# Load global custom CSS styling
load_custom_css()

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv("used_car_cleaned.csv")

df_raw = load_data()

# Hero Header
st.markdown('<div class="plate">DATA EXPLORATION</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Browse <span>Vehicle Dataset</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Search, filter, and inspect the catalog of pre-owned vehicle records used to train the ML prediction engine.</p>', unsafe_allow_html=True)

st.markdown("---")

# Sidebar Filters
st.sidebar.markdown('<div class="section-label">🔍 Filter Catalog</div>', unsafe_allow_html=True)

# Brand filter
brands = sorted(df_raw["Brand"].dropna().unique())
selected_brands = st.sidebar.multiselect("Select Brands", brands, default=[])

# Transmission filter
transmissions = sorted(df_raw["Transmission"].dropna().unique())
selected_trans = st.sidebar.multiselect("Transmission Type", transmissions, default=[])

# Fuel Type filter
fuels = sorted(df_raw["FuelType"].dropna().unique())
selected_fuels = st.sidebar.multiselect("Fuel Type", fuels, default=[])

# Owner filter
owners = sorted(df_raw["Owner"].dropna().unique())
selected_owners = st.sidebar.multiselect("Ownership Status", owners, default=[])

# Price Range Slider
min_price = int(df_raw["AskPrice"].min())
max_price = int(df_raw["AskPrice"].max())
price_range = st.sidebar.slider(
    "Ask Price Range (₹)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)
)

# KM Driven Slider
min_km = int(df_raw["kmDriven"].min())
max_km = int(df_raw["kmDriven"].max())
km_range = st.sidebar.slider(
    "Kilometers Driven Range",
    min_value=min_km,
    max_value=max_km,
    value=(min_km, max_km)
)

# Filter Logic
df_filtered = df_raw.copy()

if selected_brands:
    df_filtered = df_filtered[df_filtered["Brand"].isin(selected_brands)]

if selected_trans:
    df_filtered = df_filtered[df_filtered["Transmission"].isin(selected_trans)]

if selected_fuels:
    df_filtered = df_filtered[df_filtered["FuelType"].isin(selected_fuels)]

if selected_owners:
    df_filtered = df_filtered[df_filtered["Owner"].isin(selected_owners)]

# Price and Mileage filters
df_filtered = df_filtered[
    (df_filtered["AskPrice"] >= price_range[0]) & 
    (df_filtered["AskPrice"] <= price_range[1])
]
df_filtered = df_filtered[
    (df_filtered["kmDriven"] >= km_range[0]) & 
    (df_filtered["kmDriven"] <= km_range[1])
]

# Statistics display
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="dash-panel" style="margin-top:0px; padding:15px; text-align:left;">
        <div class="odometer-label">📊 Records Matched</div>
        <div style="font-size: 1.8rem; font-weight:600; color:#FFB100; font-family:'IBM Plex Mono', monospace;">
            {len(df_filtered)} / {len(df_raw)}
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    avg_matched_price = df_filtered["AskPrice"].mean() if len(df_filtered) > 0 else 0
    st.markdown(f"""
    <div class="dash-panel" style="margin-top:0px; padding:15px; text-align:left;">
        <div class="odometer-label">💰 Avg. Price of Selection</div>
        <div style="font-size: 1.8rem; font-weight:600; color:#2FA88A; font-family:'IBM Plex Mono', monospace;">
            ₹ {avg_matched_price:,.0f}
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    avg_matched_km = df_filtered["kmDriven"].mean() if len(df_filtered) > 0 else 0
    st.markdown(f"""
    <div class="dash-panel" style="margin-top:0px; padding:15px; text-align:left;">
        <div class="odometer-label">🛣️ Avg. KM of Selection</div>
        <div style="font-size: 1.8rem; font-weight:600; color:#E8E6E1; font-family:'IBM Plex Mono', monospace;">
            {avg_matched_km:,.0f} km
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Dataframe view
st.dataframe(
    df_filtered,
    use_container_width=True,
    height=500
)

# Export Data Button
csv_data = df_filtered.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Download Filtered CSV",
    data=csv_data,
    file_name="filtered_used_cars.csv",
    mime="text/csv",
    use_container_width=True
)

st.markdown('<div class="footnote">Used Car Dataset Catalog • Used Car Prediction Hub</div>', unsafe_allow_html=True)