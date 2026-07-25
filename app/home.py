import streamlit as st

def home_page():

    # ==========================
    # Title
    # ==========================

    st.markdown(
        """
        <h1 style='text-align:center;color:#00C6FF;'>
        🌍 Smart Air Pollution Prediction &
        <br>Pollution Reduction Recommendation System
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        """
        <h3 style='text-align:center;color:white;'>
        🌎 Live AQI Monitoring & Prediction
        </h3>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # ==========================
    # Project Statistics
    # ==========================

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="🌍 Total Countries",
            value="175"
        )

    with col2:
        st.metric(
            label="🏙️ Total Cities",
            value="20,000+"
        )

    st.markdown("---")

    # ==========================
    # Features
    # ==========================

    st.markdown("## ✨ Features")

    col3, col4 = st.columns(2)

    with col3:
        st.success("""
✅ Global AQI Prediction

✅ India AQI Prediction

✅ Interactive Dashboard
""")

    with col4:
        st.info("""
❤️ Health Recommendations

🌱 Pollution Reduction Tips

🤖 Machine Learning Based
""")

    st.markdown("---")

    # ==========================
    # Start Prediction
    # ==========================

    st.markdown(
        """
        <h2 style='text-align:center;color:#00FFAA;'>
        Predict Air Quality & Get Smart Recommendations
        </h2>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    if st.button("🚀 Start Prediction", use_container_width=True):
        st.success(
            "👉 Please select **🤖 Prediction** from the left sidebar to start predicting AQI."
        )

    st.markdown("---")

    # ==========================
    # About
    # ==========================

    st.header("📖 About the Project")

    st.write("""
The **Smart Air Pollution Prediction & Pollution Reduction Recommendation System**
is a Machine Learning-based application that predicts the **Air Quality Index (AQI)**
using environmental pollutant values.

### 🌟 Key Highlights

- 🌍 Predict AQI for Global and India datasets
- 📊 Interactive dashboard with pollution insights
- ❤️ Health impact based on AQI category
- 🌱 Personalized pollution reduction recommendations
- 🤖 Powered by Machine Learning (Random Forest Regressor)

This project aims to help users understand air quality conditions and encourage healthier, environmentally conscious decisions.
""")

    st.markdown("---")

    st.caption("© 2026 Smart Air Pollution Prediction & Pollution Reduction Recommendation System")