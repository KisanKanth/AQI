import streamlit as st
import pickle
import pandas as pd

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

    # Predict
    prediction = model.predict(features)[0]

    # Display PM2.5 Value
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

    # AQI Meter
    st.progress(min(int(prediction), 100))

    # Additional Information
    st.markdown("### Air Quality Interpretation")

    if prediction <= 50:
        st.write("Air quality is satisfactory and poses little or no risk.")

    elif prediction <= 100:
        st.write("Air quality is acceptable. Some pollutants may affect sensitive individuals.")

    elif prediction <= 150:
        st.write("Sensitive groups may experience health effects.")

    elif prediction <= 200:
        st.write("Everyone may begin to experience health effects.")

    else:
        st.write("Health warnings of emergency conditions. Avoid outdoor activities.")