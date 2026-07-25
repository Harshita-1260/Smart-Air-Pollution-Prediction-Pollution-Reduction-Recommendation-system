import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ============================
# Load Dataset
# ============================

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "global pollution dataset.csv")


def dashboard_page():

    st.title("📊 Air Pollution Dashboard")

    st.markdown("---")

    # ============================
    # Metrics
    # ============================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🌍 Countries", df["Country"].nunique())

    with col2:
        st.metric("🏙 Cities", df["City"].nunique())

    with col3:
        st.metric("📈 Average AQI", round(df["AQI Value"].mean(), 2))

    with col4:
        st.metric("🔥 Maximum AQI", int(df["AQI Value"].max()))

    st.markdown("---")

    # ============================
    # Top Polluted Cities
    # ============================

    st.subheader("🏙 Top 10 Polluted Cities")

    top = (
        df.groupby("City")["AQI Value"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    fig = plt.figure(figsize=(10, 5))

    plt.bar(top.index, top.values)

    plt.xticks(rotation=45)

    plt.ylabel("Average AQI")

    st.pyplot(fig)

    # ============================
    # AQI Categories
    # ============================

    st.subheader("🌈 AQI Category Distribution")

    st.bar_chart(df["AQI Category"].value_counts())

    # ============================
    # Top Polluted Countries
    # ============================

    st.subheader("🌍 Top 10 Polluted Countries")

    country = (
        df.groupby("Country")["AQI Value"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    fig2 = plt.figure(figsize=(10, 5))

    plt.bar(country.index, country.values)

    plt.xticks(rotation=45)

    plt.ylabel("Average AQI")

    st.pyplot(fig2)

    # ============================
    # Dataset Preview
    # ============================

    st.subheader("📄 Dataset Preview")

    st.dataframe(df.head(10), use_container_width=True)