import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("global pollution dataset.csv")


def dashboard_page():

    st.header("Dashboard")

    st.subheader("Top 10 Polluted Cities")

    top = df.groupby("City")["AQI Value"].mean().sort_values(ascending=False).head(10)

    fig = plt.figure(figsize=(10,5))

    plt.bar(top.index, top.values)

    plt.xticks(rotation=45)

    plt.ylabel("Average AQI")

    st.pyplot(fig)

    st.subheader("AQI Category")

    st.bar_chart(df["AQI Category"].value_counts())