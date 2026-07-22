import streamlit as st

def home_page():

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

    st.markdown("")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="📊 Total Countries",
            value="175"
        )

    with col2:
        st.metric(
            label="🌆 Total Cities",
            value="20,000+"
        )

    st.markdown("---")

    col3, col4 = st.columns(2)

    with col3:

        st.info(
            """
### 🤖 Machine Learning Model

Random Forest Regressor
            """
        )

    with col4:

        st.success(
            """
### 🎯 Model Accuracy

98.2%
            """
        )

    st.markdown("---")

    st.markdown(
        """
        <h2 style='text-align:center;color:#00FFAA;'>
        🌱 Predict AQI & Get Pollution Reduction Suggestions
        </h2>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.button(
        "🚀 Start Prediction",
        use_container_width=True
    )
    
  
    st.markdown("---")

    st.header("📖 About the Project")

    st.write("""
    The Smart Air Pollution Prediction & Pollution Reduction Recommendation System
    predicts the Air Quality Index (AQI) using a Machine Learning model
    (Random Forest Regressor).

    It also provides:
    - 🌍 AQI Prediction
    - 📊 Interactive Dashboard
    - 💡 Pollution Reduction Suggestions
    - ❤️ Health Recommendations
    """)