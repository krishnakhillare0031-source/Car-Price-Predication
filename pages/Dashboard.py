import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_custom_css, apply_plotly_theme

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load global custom CSS styling
load_custom_css()

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv("used_car_cleaned.csv")

df = load_data()

# Hero Header
st.markdown('<div class="plate">KEY PERFORMANCE INDICATORS</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Market Overview <span>Dashboard</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Explore key statistics, fuel distributions, and overall sample records of the pre-owned vehicle market dataset.</p>', unsafe_allow_html=True)

st.markdown("---")

# KPI Cards with custom panel style
total_cars = len(df)
total_brands = df["Brand"].nunique()
avg_price = df["AskPrice"].mean()
max_price = df["AskPrice"].max()

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="dash-panel" style="margin-top:0px; padding:20px;">
        <div class="odometer-label">🚗 Total Cars</div>
        <div class="odometer" style="font-size: 1.8rem; padding: 10px 15px;">{total_cars:,}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="dash-panel" style="margin-top:0px; padding:20px;">
        <div class="odometer-label">🏷️ Total Brands</div>
        <div class="odometer" style="font-size: 1.8rem; padding: 10px 15px;">{total_brands}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="dash-panel" style="margin-top:0px; padding:20px;">
        <div class="odometer-label">💰 Average Price</div>
        <div class="odometer" style="font-size: 1.8rem; padding: 10px 15px; color:#2FA88A; text-shadow: 0 0 10px rgba(47,168,138,0.35);">₹{avg_price:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="dash-panel" style="margin-top:0px; padding:20px;">
        <div class="odometer-label">🔥 Highest Price</div>
        <div class="odometer" style="font-size: 1.8rem; padding: 10px 15px; color:#FF5C5C; text-shadow: 0 0 10px rgba(255,92,92,0.35);">₹{max_price:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Charts section
left, right = st.columns(2)

with left:
    fig_hist = px.histogram(
        df,
        x="AskPrice",
        nbins=30,
        title="Car Price Distribution (INR)",
        color_discrete_sequence=['#FFB100']
    )
    apply_plotly_theme(fig_hist)
    st.plotly_chart(fig_hist, use_container_width=True)

with right:
    # Fuel Type Distribution - Pie chart with custom colors matching our theme
    fig_pie = px.pie(
        df,
        names="FuelType",
        title="Fuel Type Breakdown",
        color_discrete_sequence=['#FFB100', '#2FA88A', '#FF5C5C', '#9AA0AC']
    )
    apply_plotly_theme(fig_pie)
    st.plotly_chart(fig_pie, use_container_width=True)

left2, right2 = st.columns(2)

with left2:
    brand_count = df["Brand"].value_counts().head(10)
    fig_bar = px.bar(
        x=brand_count.index,
        y=brand_count.values,
        title="Top 10 Car Brands",
        labels={'x': 'Brand', 'y': 'Count'},
        color_discrete_sequence=['#FFB100']
    )
    apply_plotly_theme(fig_bar)
    st.plotly_chart(fig_bar, use_container_width=True)

with right2:
    fig_scatter = px.scatter(
        df,
        x="kmDriven",
        y="AskPrice",
        color="FuelType",
        title="KM Driven vs Ask Price",
        color_discrete_map={'Petrol': '#FFB100', 'Diesel': '#2FA88A', 'CNG': '#FF5C5C', 'LPG': '#9AA0AC'}
    )
    apply_plotly_theme(fig_scatter)
    st.plotly_chart(fig_scatter, use_container_width=True)

st.markdown("---")
st.markdown('<div class="section-label">📋 Recent Listings Sample</div>', unsafe_allow_html=True)
st.dataframe(df.head(15), use_container_width=True)

st.markdown('<div class="footnote">Market Overview Dashboard • Used Car Prediction Hub</div>', unsafe_allow_html=True)
