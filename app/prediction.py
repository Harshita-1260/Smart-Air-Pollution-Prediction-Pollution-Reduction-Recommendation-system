import streamlit as st
import pandas as pd
from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(BASE_DIR / "models" / "model.pkl")
country_encoder = joblib.load(BASE_DIR / "models" / "country_encoder.pkl")
city_encoder = joblib.load(BASE_DIR / "models" / "city_encoder.pkl")

def prediction_page():

    st.header("Predict AQI")

    country = st.text_input("Country")

    city = st.text_input("City")

    co = st.number_input("CO AQI Value", 0)

    ozone = st.number_input("Ozone AQI Value", 0)

    no2 = st.number_input("NO2 AQI Value", 0)

    pm25 = st.number_input("PM2.5 AQI Value", 0)

    if st.button("Predict"):

        try:

            country = country_encoder.transform([country])[0]

            city = city_encoder.transform([city])[0]

            sample = pd.DataFrame({

                "Country":[country],

                "City":[city],

                "CO AQI Value":[co],

                "Ozone AQI Value":[ozone],

                "NO2 AQI Value":[no2],

                "PM2.5 AQI Value":[pm25]

            })

            prediction = model.predict(sample)

            st.success(f"Predicted AQI : {prediction[0]:.2f}")

        except:

            st.error("Country or City not found in dataset.")