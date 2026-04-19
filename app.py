
import streamlit as st
import numpy as np
import joblib

# Load model from Google Drive
model = joblib.load("/content/drive/MyDrive/concrete_model.pkl")

# Page config
st.set_page_config(page_title="Concrete Strength Predictor", layout="centered")

# Styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    h1 {
        color: #2E86C1;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("🏗️ Concrete Strength Prediction")
st.markdown("### Enter mix values to predict compressive strength")

st.divider()

# Input fields
col1, col2 = st.columns(2)

with col1:
    cement = st.number_input("Cement (kg/m³)", 100.0, 600.0, 300.0)
    slag = st.number_input("Slag (kg/m³)", 0.0, 400.0, 0.0)
    flyash = st.number_input("Fly Ash (kg/m³)", 0.0, 300.0, 0.0)
    water = st.number_input("Water (kg/m³)", 100.0, 300.0, 150.0)

with col2:
    superplasticizer = st.number_input("Superplasticizer", 0.0, 50.0, 5.0)
    coarseagg = st.number_input("Coarse Aggregate", 800.0, 1500.0, 1000.0)
    fineagg = st.number_input("Fine Aggregate", 500.0, 1200.0, 800.0)
    age = st.number_input("Age (days)", 1, 365, 28)

st.divider()

# Prediction button
if st.button("🔍 Predict Strength"):
    input_data = np.array([[cement, slag, flyash, water,
                            superplasticizer, coarseagg,
                            fineagg, age]])

    prediction = model.predict(input_data)[0]

    st.success(f"💪 Predicted Strength: {prediction:.2f} MPa")

    if prediction > 40:
        st.info("✅ High Strength Concrete")
    elif prediction > 25:
        st.warning("⚠️ Medium Strength Concrete")
    else:
        st.error("❌ Low Strength Concrete")

st.markdown("""
---
<div style='text-align: center; padding: 10px; border-top: 1px solid #ddd;'>
    <p style='color:#2E86C1; font-weight:bold;'>🚀 Developed by Abhishek</p>
    <p style='color:gray;'>Concrete Strength Prediction App</p>
</div>
""", unsafe_allow_html=True)
