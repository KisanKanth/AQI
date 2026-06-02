import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# Load trained model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Page Configuration
st.set_page_config(
    page_title="Air Quality Prediction System",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 Air Quality Prediction System")
st.write("Predict PM2.5 concentration using weather conditions.")

# User Inputs
temperature = st.number_input(
    "Temperature (°C)",
    min_value=0.0,
    max_value=60.0,
    value=25.0
)

humidity = st.number_input(
    "Humidity (%)",
    min_value=0.0,
    max_value=100.0,
    value=60.0
)

wind_speed = st.number_input(
    "Wind Speed (km/h)",
    min_value=0.0,
    max_value=100.0,
    value=10.0
)

# Prediction Button
if st.button("Predict Air Quality"):

    # Create DataFrame with correct column names
    features = pd.DataFrame(
        [[temperature, humidity, wind_speed]],
        columns=["Temperature", "Humidity", "WindSpeed"]
    )

    # Predict PM2.5
    prediction = model.predict(features)[0]

    # Display Prediction
    st.success(
        f"Predicted PM2.5 Level: {prediction:.2f}"
    )

    # AQI Category
    if prediction <= 50:
        category = "Good 😊"
        st.success(f"AQI Category: {category}")

    elif prediction <= 100:
        category = "Moderate 😐"
        st.warning(f"AQI Category: {category}")

    elif prediction <= 150:
        category = "Unhealthy for Sensitive Groups 😷"
        st.warning(f"AQI Category: {category}")

    elif prediction <= 200:
        category = "Unhealthy 🚨"
        st.error(f"AQI Category: {category}")

    else:
        category = "Very Unhealthy ☠️"
        st.error(f"AQI Category: {category}")

    # AQI Progress Meter
    st.markdown("### AQI Meter")

    progress_value = min(max(int(prediction), 0), 100)

    st.progress(progress_value)

    # Health Recommendation
    st.markdown("### Health Recommendation")

    if prediction <= 50:
        st.write(
            "Air quality is satisfactory and poses little or no health risk."
        )

    elif prediction <= 100:
        st.write(
            "Air quality is acceptable. Sensitive individuals should take precautions."
        )

    elif prediction <= 150:
        st.write(
            "People with respiratory issues should limit prolonged outdoor exposure."
        )

    elif prediction <= 200:
        st.write(
            "Everyone may begin to experience health effects. Reduce outdoor activities."
        )

    else:
        st.write(
            "Health alert: serious health effects possible. Stay indoors if possible."
        )

    # AQI Visualization
    st.markdown("### 📊 Air Quality Visualization")

    aqi_levels = {
        "Good": 50,
        "Moderate": 100,
        "USG": 150,
        "Unhealthy": 200,
        "Very Unhealthy": 300
    }

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(
        list(aqi_levels.keys()),
        list(aqi_levels.values())
    )

    ax.axhline(
        y=prediction,
        linestyle="--",
        linewidth=2,
        label=f"Predicted PM2.5 = {prediction:.2f}"
    )

    ax.set_title("AQI Category Comparison")
    ax.set_ylabel("PM2.5 Value")
    ax.legend()

    st.pyplot(fig)

    # Summary
    st.markdown("### Prediction Summary")

    st.info(
        f"""
        Temperature: {temperature} °C
        
        Humidity: {humidity} %
        
        Wind Speed: {wind_speed} km/h
        
        Predicted PM2.5: {prediction:.2f}
        
        AQI Category: {category}
        """
    )