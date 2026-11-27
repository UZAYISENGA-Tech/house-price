
import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("house_price_model.sav")

model = load_model()

# Application title
st.title("🏠 House Price Prediction System")

st.write(
    "This application predicts the estimated market price "
    "of a house based on its characteristics in Rwanda."
)

st.divider()

# House information
st.subheader("Enter House Details")

area = st.number_input("House Area (m²)", min_value=1.0, value=120.0)
bedrooms = st.number_input("Number of Bedrooms", min_value=0, value=3)
bathrooms = st.number_input("Number of Bathrooms", min_value=0, value=2)
age = st.number_input("House Age (Years)", min_value=0, value=5)
distance = st.number_input("Distance to City Centre (km)", min_value=0.0, value=4.0)
parking = st.number_input("Parking Spaces", min_value=0, value=1)

neighborhood = st.selectbox(
    "Neighborhood",
    ["Gasabo", "Huye", "Kicukiro", "Kigali City", "Musanze", "Nyarugenge"]
)

# Prediction button
if st.button("Predict House Price"):

    new_house = pd.DataFrame({
        "Area_m2": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "House_Age_Years": [age],
        "Distance_to_City_km": [distance],
        "Parking_Spaces": [parking],
        "Neighborhood": [neighborhood]
    })

    predicted_price = model.predict(new_house)[0]

    st.success(
        f"Estimated House Price: {predicted_price:.2f} Million RWF"
    )

    st.info("This is an estimated price, not a confirmed market value.")
