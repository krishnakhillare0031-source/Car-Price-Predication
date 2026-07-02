import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_custom_css, apply_plotly_theme

st.set_page_config(
    page_title="Insights",
    page_icon="📈",
    layout="wide"
)

# Load global custom CSS styling
load_custom_css()

# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_csv("used_car_cleaned.csv")
    df["AskPrice"] = pd.to_numeric(df["AskPrice"], errors="coerce")
    df["kmDriven"] = pd.to_numeric(df["kmDriven"], errors="coerce")
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
    return df

df = load_data()

# Hero Header
st.markdown('<div class="plate">MARKET INSIGHTS</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Analytical <span>Market Intelligence</span></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">Explore deep statistical correlations, market trends, and vehicle distributions in the used car inventory.</p>', unsafe_allow_html=True)

st.markdown("---")

# Layout charts into interactive tabs
tab_price, tab_trends, tab_category = st.tabs([
    "💰 Price Analysis", 
    "📈 Usage & Trends", 
    "🏷️ Category Breakdowns"
])

# ==========================================
# TAB 1: PRICE ANALYSIS
# ==========================================
with tab_price:
    st.markdown('<div class="section-label">Brand & Valuation Diagnostics</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([5, 4])
    
    with col1:
        # Average Price by Brand
        avg_brand = (
            df.groupby("Brand")["AskPrice"]
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )
        fig1 = px.bar(
            avg_brand,
            x="Brand",
            y="AskPrice",
            title="Average Valuation by Brand (INR)",
            color="AskPrice",
            color_continuous_scale="Oranges"
        )
        apply_plotly_theme(fig1)
        st.plotly_chart(fig1, use_container_width=True)
        
    with col2:
        # Price Histogram
        fig4 = px.histogram(
            df,
            x="AskPrice",
            nbins=30,
            title="Car Valuation Range Distribution",
            color_discrete_sequence=['#FFB100']
        )
        apply_plotly_theme(fig4)
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<div class="section-label">🏆 Top 10 Most Expensive Listings</div>', unsafe_allow_html=True)
    top10 = df.sort_values(by="AskPrice", ascending=False).head(10)
    st.dataframe(top10, use_container_width=True)

# ==========================================
# TAB 2: USAGE & TRENDS
# ==========================================
with tab_trends:
    st.markdown('<div class="section-label">Depreciation & Mileage Trends</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # KM Driven vs Price
        fig5 = px.scatter(
            df,
            x="kmDriven",
            y="AskPrice",
            color="FuelType",
            title="Odometer Mileage (KM) vs Ask Price",
            color_discrete_map={'Petrol': '#FFB100', 'Diesel': '#2FA88A', 'CNG': '#FF5C5C', 'LPG': '#9AA0AC'},
            hover_data=["Brand", "model"]
        )
        apply_plotly_theme(fig5)
        st.plotly_chart(fig5, use_container_width=True)
        
    with col2:
        # Year vs Price
        fig6 = px.scatter(
            df,
            x="Year",
            y="AskPrice",
            color="Transmission",
            title="Manufacturing Year vs Ask Price",
            color_discrete_map={'Manual': '#FFB100', 'Automatic': '#2FA88A'},
            hover_data=["Brand", "model"]
        )
        apply_plotly_theme(fig6)
        st.plotly_chart(fig6, use_container_width=True)

    st.markdown('<div class="section-label">Vehicle Age Impact</div>', unsafe_allow_html=True)
    
    # Age vs Price Boxplot
    fig7 = px.box(
        df,
        x="Age",
        y="AskPrice",
        title="Vehicle Age vs Ask Price Bracket",
        color_discrete_sequence=['#FFB100']
    )
    apply_plotly_theme(fig7)
    st.plotly_chart(fig7, use_container_width=True)

# ==========================================
# TAB 3: CATEGORY BREAKDOWNS
# ==========================================
with tab_category:
    st.markdown('<div class="section-label">Categorical Market Share</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Fuel Type Pie
        fuel = df["FuelType"].value_counts().reset_index()
        fuel.columns = ["Fuel Type", "Count"]
        fig2 = px.pie(
            fuel,
            names="Fuel Type",
            values="Count",
            title="Fuel Type Distribution",
            hole=0.45,
            color_discrete_sequence=['#FFB100', '#2FA88A', '#FF5C5C', '#9AA0AC']
        )
        apply_plotly_theme(fig2)
        st.plotly_chart(fig2, use_container_width=True)
        
    with col2:
        # Transmission Bar
        trans = df["Transmission"].value_counts().reset_index()
        trans.columns = ["Transmission", "Count"]
        fig8 = px.bar(
            trans,
            x="Transmission",
            y="Count",
            title="Transmission Type Distribution",
            color="Transmission",
            color_discrete_map={'Manual': '#FFB100', 'Automatic': '#2FA88A'}
        )
        apply_plotly_theme(fig8)
        st.plotly_chart(fig8, use_container_width=True)
        
    st.markdown('<div class="section-label">Ownership Structure</div>', unsafe_allow_html=True)
    
    # Ownership Bar
    owner = df["Owner"].value_counts().reset_index()
    owner.columns = ["Owner", "Count"]
    fig3 = px.bar(
        owner,
        x="Owner",
        y="Count",
        title="Listing Volume by Ownership Tier",
        color="Count",
        color_continuous_scale="YlOrBr"
    )
    apply_plotly_theme(fig3)
    st.plotly_chart(fig3, use_container_width=True)

st.markdown('<div class="footnote">Market Insights Dashboard • Used Car Prediction Hub</div>', unsafe_allow_html=True)