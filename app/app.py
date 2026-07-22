import streamlit as st
from prediction import prediction_page
from dashboard import dashboard_page
from recommendation import recommendation_page
from home import home_page

st.set_page_config(
    page_title="Smart Air Pollution Prediction",
    page_icon="🌍",
    layout="wide"
)


menu = st.sidebar.radio(

    "Navigation",

    [

        "🏠 Home",

        "📊 Dashboard",

        "🤖 Prediction",

        "💡 Recommendation"

    ]

)
if menu == "🏠 Home":
    home_page()

elif menu == "📊 Dashboard":
    dashboard_page()

elif menu == "🤖 Prediction":
    prediction_page()

elif menu == "💡 Recommendation":
    recommendation_page()
if menu == "Home":

    st.header("Welcome")

    st.write("""
    This project predicts Air Quality Index (AQI)
    using Machine Learning.

    Features

    • AQI Prediction

    • Dashboard

    • Pollution Analysis

    • Health Recommendations
    """)

elif menu == "Predict AQI":

    prediction_page()

elif menu == "Dashboard":

    dashboard_page()

elif menu == "Recommendations":

    recommendation_page()

