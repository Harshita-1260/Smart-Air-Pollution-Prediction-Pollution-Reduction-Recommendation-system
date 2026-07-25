import streamlit as st


def recommendation_page():

    st.title("🌱 Pollution Reduction Recommendations")

    st.markdown(
        """
        Select a pollutant to view its health effects and
        practical ways to reduce pollution.
        """
    )

    st.markdown("---")

    pollutant = st.selectbox(
        "🧪 Select Pollutant",
        [
            "PM2.5",
            "PM10",
            "CO",
            "NO2",
            "SO2",
            "O3"
        ]
    )

    st.markdown("---")

    if pollutant == "PM2.5":

        st.subheader("🟠 PM2.5 (Fine Particulate Matter)")

        st.error("Health Effects")
        st.write("""
- Can enter deep into the lungs.
- Causes asthma and respiratory diseases.
- Long-term exposure may increase heart disease risk.
        """)

        st.success("Pollution Reduction Tips")
        st.write("""
✅ Use public transport or carpool.

✅ Avoid burning garbage.

✅ Plant more trees.

✅ Wear an N95 mask during high AQI days.

✅ Use air purifiers indoors.
        """)

    elif pollutant == "PM10":

        st.subheader("🟡 PM10")

        st.error("Health Effects")
        st.write("""
- Causes coughing and throat irritation.
- Reduces lung function.
- Can trigger allergies.
        """)

        st.success("Pollution Reduction Tips")
        st.write("""
✅ Sprinkle water on dusty roads.

✅ Cover construction sites.

✅ Avoid open burning.

✅ Increase green cover.
        """)

    elif pollutant == "CO":

        st.subheader("🔴 Carbon Monoxide (CO)")

        st.error("Health Effects")
        st.write("""
- Reduces oxygen supply to the body.
- Causes headache and dizziness.
- High exposure can be life-threatening.
        """)

        st.success("Pollution Reduction Tips")
        st.write("""
✅ Maintain vehicles regularly.

✅ Improve industrial emission control.

✅ Avoid using generators indoors.

✅ Promote clean fuels.
        """)

    elif pollutant == "NO2":

        st.subheader("🟣 Nitrogen Dioxide (NO₂)")

        st.error("Health Effects")
        st.write("""
- Irritates the lungs.
- Worsens asthma.
- Can increase respiratory infections.
        """)

        st.success("Pollution Reduction Tips")
        st.write("""
✅ Reduce traffic congestion.

✅ Use public transport.

✅ Encourage electric vehicles.

✅ Improve industrial filters.
        """)

    elif pollutant == "SO2":

        st.subheader("🟤 Sulfur Dioxide (SO₂)")

        st.error("Health Effects")
        st.write("""
- Causes breathing difficulty.
- Irritates the eyes and throat.
- Can damage crops and forests.
        """)

        st.success("Pollution Reduction Tips")
        st.write("""
✅ Use low-sulfur fuels.

✅ Install pollution control equipment.

✅ Reduce coal burning.

✅ Increase renewable energy usage.
        """)

    else:

        st.subheader("🔵 Ozone (O₃)")

        st.error("Health Effects")
        st.write("""
- Causes chest pain.
- Reduces lung function.
- Irritates the respiratory system.
        """)

        st.success("Pollution Reduction Tips")
        st.write("""
✅ Reduce vehicle emissions.

✅ Limit industrial pollution.

✅ Avoid outdoor activities during high ozone levels.

✅ Increase green spaces.
        """)

    st.markdown("---")

    st.info(
        "💡 **Tip:** Small lifestyle changes like using public transport, planting trees, and reducing energy consumption can significantly improve air quality."
    )