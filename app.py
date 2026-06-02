import streamlit as st
import pickle
import numpy as np

# Load model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="Air Quality Prediction",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Air Quality Prediction System")
st.write("Predict PM2.5 concentration using weather conditions")

# Inputs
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

if st.button("Predict Air Quality"):

    features = np.array(
        [[temperature, humidity, wind_speed]]
    )

    prediction = model.predict(features)[0]

    st.success(
        f"Predicted PM2.5 Level: {prediction:.2f}"
    )

    if prediction <= 50:
        st.info("Air Quality: Good 😊")

    elif prediction <= 100:
        st.warning("Air Quality: Moderate 😐")

    else:
        st.error("Air Quality: Poor 😷")