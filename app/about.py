import streamlit as st


def about_page():

    st.title("📖 About the Project")

    st.markdown("---")

    st.markdown("""
## 🌍 Smart Air Pollution Prediction & Pollution Reduction Recommendation System

This project is a **Machine Learning-based web application** that predicts the
**Air Quality Index (AQI)** using environmental pollutant data.

The system analyzes pollutant values and predicts AQI while also providing
health advice and pollution reduction recommendations to help users make
informed decisions about air quality.
""")

    st.markdown("---")

    st.header("🎯 Objectives")

    st.write("""
- Predict Air Quality Index (AQI) accurately.
- Analyze pollution levels using Machine Learning.
- Raise awareness about air pollution.
- Provide health recommendations based on AQI.
- Suggest practical ways to reduce pollution.
""")

    st.markdown("---")

    st.header("⚙️ Technologies Used")

    col1, col2 = st.columns(2)

    with col1:
        st.success("""
**Programming Language**

• Python
""")

        st.success("""
**Libraries**

• Pandas

• NumPy

• Scikit-learn

• Matplotlib

• Joblib
""")

    with col2:
        st.info("""
**Framework**

• Streamlit
""")

        st.info("""
**Machine Learning**

• Random Forest Regressor
""")

    st.markdown("---")

    st.header("✨ Project Features")

    st.write("""
✅ Global AQI Prediction

✅ India AQI Prediction

✅ Interactive Dashboard

✅ Pollution Reduction Recommendations

✅ Health Recommendations

✅ User-Friendly Interface
""")

    st.markdown("---")

    st.header("📊 Datasets Used")

    st.write("""
🌍 Global Air Pollution Dataset

🇮🇳 India Air Quality Dataset
""")

    st.markdown("---")

    st.header("👩‍💻 Developer")

    st.write("""
**Harshita Srivastava**

B.Tech Computer Science & Engineering

Machine Learning & Data Science Enthusiast
""")

    st.markdown("---")

    st.success(
        "🌱 Small changes today can lead to cleaner air and a healthier tomorrow."
    )