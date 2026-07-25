import streamlit as st
import pandas as pd
from pathlib import Path
import joblib
from utils import get_aqi_info


# ===============================
# Load Models
# ===============================

BASE_DIR = Path(__file__).resolve().parent.parent

global_model = joblib.load(
    BASE_DIR / "model" / "global_model.pkl"
)

india_model = joblib.load(
    BASE_DIR / "model" / "india_model.pkl"
)

country_encoder = joblib.load(
    BASE_DIR / "model" / "country_encoder.pkl"
)

city_encoder = joblib.load(
    BASE_DIR / "model" / "city_encoder.pkl"
)


# ===============================
# Show AQI Result
# ===============================

def show_result(aqi):

    category, health, tips = get_aqi_info(aqi)

    st.markdown("---")

    st.metric(
        "Predicted AQI",
        f"{aqi:.2f}"
    )

    st.markdown(f"## {category}")

    st.info(health)

    st.markdown("### 🌱 Pollution Reduction Tips")

    for tip in tips:
        st.write("✅", tip)

    st.markdown("### 📈 AQI Level")

    progress = min(max(aqi / 500, 0.0), 1.0)

    st.progress(progress)

    st.caption(f"AQI Score: {aqi:.2f} / 500")


# ===============================
# Prediction Page
# ===============================

def prediction_page():

    st.title("🌍 Smart Air Pollution Prediction")

    dataset = st.radio(
        "Choose Prediction",
        [
            "🌍 Global AQI",
            "🇮🇳 India AQI"
        ]
    )

    st.divider()


    # =====================================================
    # GLOBAL AQI
    # =====================================================

    if dataset == "🌍 Global AQI":

        st.subheader("Global AQI Prediction")

        country = st.selectbox(
            "🌍 Select Country",
            list(country_encoder.classes_)
        )

        city = st.selectbox(
            "🏙️ Select City",
            list(city_encoder.classes_)
        )

        co = st.number_input(
            "CO AQI Value",
            min_value=0.0
        )

        ozone = st.number_input(
            "Ozone AQI Value",
            min_value=0.0
        )

        no2 = st.number_input(
            "NO2 AQI Value",
            min_value=0.0
        )

        pm25 = st.number_input(
            "PM2.5 AQI Value",
            min_value=0.0
        )

        if st.button("Predict Global AQI"):

            try:

                country_encoded = country_encoder.transform(
                    [country]
                )[0]

                city_encoded = city_encoder.transform(
                    [city]
                )[0]

                sample = pd.DataFrame({
                    "Country": [country_encoded],
                    "City": [city_encoded],
                    "CO AQI Value": [co],
                    "Ozone AQI Value": [ozone],
                    "NO2 AQI Value": [no2],
                    "PM2.5 AQI Value": [pm25]
                })

                prediction = global_model.predict(sample)

                aqi = float(prediction[0])

                show_result(aqi)

            except Exception as e:

                st.error(
                    f"Prediction Error: {e}"
                )


    # =====================================================
    # INDIA AQI
    # =====================================================

    elif dataset == "🇮🇳 India AQI":

        st.subheader("India AQI Prediction")

        pm25 = st.number_input(
            "PM2.5",
            min_value=0.0
        )

        pm10 = st.number_input(
            "PM10",
            min_value=0.0
        )

        no = st.number_input(
            "NO",
            min_value=0.0
        )

        no2 = st.number_input(
            "NO2",
            min_value=0.0
        )

        nox = st.number_input(
            "NOx",
            min_value=0.0
        )

        nh3 = st.number_input(
            "NH3",
            min_value=0.0
        )

        co = st.number_input(
            "CO",
            min_value=0.0
        )

        so2 = st.number_input(
            "SO2",
            min_value=0.0
        )

        o3 = st.number_input(
            "O3",
            min_value=0.0
        )

        if st.button("Predict India AQI"):

            try:

                sample = pd.DataFrame({
                    "PM2.5": [pm25],
                    "PM10": [pm10],
                    "NO": [no],
                    "NO2": [no2],
                    "NOx": [nox],
                    "NH3": [nh3],
                    "CO": [co],
                    "SO2": [so2],
                    "O3": [o3]
                })

                prediction = india_model.predict(sample)

                aqi = float(prediction[0])

                show_result(aqi)

            except Exception as e:

                st.error(
                    f"Prediction Error: {e}"
                )