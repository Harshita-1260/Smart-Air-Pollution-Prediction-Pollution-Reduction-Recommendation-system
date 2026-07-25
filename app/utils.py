def get_aqi_info(aqi):

    if aqi <= 50:
        return (
            "🟢 Good",
            "Air quality is satisfactory.",
            [
                "Enjoy outdoor activities.",
                "No special precautions needed."
            ]
        )

    elif aqi <= 100:
        return (
            "🟡 Satisfactory",
            "Minor breathing discomfort for sensitive people.",
            [
                "Limit prolonged outdoor exercise.",
                "Drink plenty of water."
            ]
        )

    elif aqi <= 200:
        return (
            "🟠 Moderate",
            "People with respiratory disease should reduce outdoor activity.",
            [
                "Wear a mask outdoors.",
                "Keep windows closed during peak pollution."
            ]
        )

    elif aqi <= 300:
        return (
            "🔴 Poor",
            "Breathing discomfort for most people.",
            [
                "Avoid outdoor exercise.",
                "Use an air purifier if available."
            ]
        )

    elif aqi <= 400:
        return (
            "🟣 Very Poor",
            "May cause respiratory illness.",
            [
                "Stay indoors.",
                "Wear an N95 mask if going outside."
            ]
        )

    else:
        return (
            "⚫ Severe",
            "Serious health effects for everyone.",
            [
                "Avoid going outside.",
                "Follow government advisories."
            ]
        )