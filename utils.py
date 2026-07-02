import streamlit as st
import os
import plotly.io as pio

def load_custom_css():
    """Reads the style.css file and injects it into the Streamlit app page."""
    css_path = os.path.join(os.path.dirname(__file__), "css", "style.css")
    if os.path.exists(css_path):
        try:
            with open(css_path, "r", encoding="utf-8") as f:
                css_content = f.read()
            st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error loading stylesheet: {e}")
    else:
        st.warning("Custom stylesheet (css/style.css) not found.")

def apply_plotly_theme(fig):
    """
    Applies custom styling to a Plotly figure to fit the premium dark-mode theme.
    Sets background, font families, gridline colors, and margins.
    """
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(
            family="'Inter', sans-serif",
            color='#E8E6E1',
            size=12
        ),
        title=dict(
            font=dict(
                family="'Oswald', sans-serif",
                color='#FFB100',
                size=18
            )
        ),
        xaxis=dict(
            gridcolor='#2E323B',
            zerolinecolor='#2E323B',
            linecolor='#2E323B',
            tickfont=dict(color='#9AA0AC'),
            title=dict(font=dict(color='#E8E6E1'))
        ),
        yaxis=dict(
            gridcolor='#2E323B',
            zerolinecolor='#2E323B',
            linecolor='#2E323B',
            tickfont=dict(color='#9AA0AC'),
            title=dict(font=dict(color='#E8E6E1'))
        ),
        legend=dict(
            bgcolor='rgba(28, 31, 38, 0.6)',
            bordercolor='#2E323B',
            borderwidth=1,
            font=dict(color='#E8E6E1')
        ),
        margin=dict(l=40, r=40, t=50, b=40)
    )
    # Color map overrides if relevant
    fig.update_traces(
        marker=dict(line=dict(color='#1C1F26', width=1))
    )
    return fig
