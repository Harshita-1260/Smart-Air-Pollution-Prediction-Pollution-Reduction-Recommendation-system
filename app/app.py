import streamlit as st

from home import home_page
from prediction import prediction_page
from dashboard import dashboard_page
from recommendation import recommendation_page
from about import about_page

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Smart Air Pollution Prediction",
    page_icon="🌍",
    layout="wide"
)

# ==========================================
# Sidebar
# ==========================================

menu = st.sidebar.radio(
    "📌 Navigation",
    [
        "🏠 Home",
        "📊 Dashboard",
        "🤖 Prediction",
        "💡 Recommendation"
    ]
)

# ==========================================
# Navigation
# ==========================================

if menu == "🏠 Home":
    home_page()

elif menu == "📊 Dashboard":
    dashboard_page()

elif menu == "🤖 Prediction":
    prediction_page()

elif menu == "💡 Recommendation":
    recommendation_page()