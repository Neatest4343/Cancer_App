import streamlit as st
import joblib
import numpy as np

# Load the model
model = joblib.load("cancer_model.pkl")

st.title(" Esther Cancer Detection System")
st.write("Enter patient details to predict if cancer is likely present.")

# Input features
age = st.number_input("Age", 1, 100, 30)
tumor_size = st.number_input("Tumor Size (cm)", 0.1, 10.0, 1.0)
pain_level = st.slider("Pain Level (1–10)", 1, 10, 3)
cough = st.selectbox("Cough Present?", ["No", "Yes"])
cough_val = 1 if cough == "Yes" else 0

# Predict button
if st.button("Predict"):
    features = np.array([[age, tumor_size, pain_level, cough_val]])
    prediction = model.predict(features)[0]

    if prediction == 1:
        st.error("⚠️ The system predicts this patient may have cancer.")
    else:
        st.success("✅ The system predicts this patient is cancer-free.")
