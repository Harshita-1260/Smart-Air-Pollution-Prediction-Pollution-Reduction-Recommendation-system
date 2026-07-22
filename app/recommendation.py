import streamlit as st

def recommendation_page():

    st.header("Pollution Reduction Tips")

    pollutant = st.selectbox(

        "Select Pollutant",

        [

            "PM2.5",

            "CO",

            "NO2",

            "Ozone"

        ]

    )

    if pollutant == "PM2.5":

        st.write("""
        • Reduce vehicle emissions

        • Plant more trees

        • Avoid burning waste
        """)

    elif pollutant == "CO":

        st.write("""
        • Maintain vehicles

        • Improve industrial emission control
        """)

    elif pollutant == "NO2":

        st.write("""
        • Reduce traffic congestion

        • Use public transport
        """)

    else:

        st.write("""
        • Reduce industrial emissions

        • Protect green areas
        """)